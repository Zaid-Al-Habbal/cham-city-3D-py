"""Moving parts: mall door, escalators, elevator and car (port of the animation code in ``Renderer.cpp``).

The C++ advances every animation by a fixed step per rendered frame (it assumes 60 fps). Here the step
is scaled by the real frame time instead, so the speeds stay the same at any frame rate: every
counter below is "frames at 60 fps", but fractional, and each update consumes ``dt * 60`` of them.
At exactly 60 fps this reproduces the C++ frame by frame.

Poses are computed from the matrices the scene constructor produced (``scene.models``) plus the
accumulated local translation, which is what the C++ ends up with after repeated
``translate(model, step)`` calls. Only the buffers that changed are uploaded again.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from pyglm import glm
from pyglm.glm import mat4, vec3

from ..scene import names as N

if TYPE_CHECKING:
    from ..camera import Camera
    from ..controller import Controller
    from .renderer import Renderer

FPS = 60.0  # the frame rate the original step sizes were tuned for
MAX_DT = 0.1  # a long frame (loading, window drag) must not teleport the animations
EPS = 1e-6

DOOR_FRAMES = 90
DOOR_STEP = 10.0  # mall door units per frame
MALL_DOOR_POSITION = vec3(-4501.33, -320.344, -2852.66)  # where the door sounds are heard
MALL_CHIME_POSITION = vec3(-4501.33, -320.344, -2652.66)

ESC_FIRST_SHIFT = 54  # frames until the belt first wraps (cntEsc starts at 55)
ESC_PERIOD = 55
ESC_STEP = vec3(-10.0, -6.5, 0.0)
ESC_RIDE_FRAMES = 400
ESC_RIDE_STEP = vec3(5.0, 3.25, 0.0)

ELE_DOOR_FRAMES = 90
ELE_DOOR_STEP = 1.05
ELE_LIFT_STEP = 3.0  # buttons move this much per frame; the rest are scaled to their model scale
ELE_CAMERA_STEP = 3.058
# (camera y range of the floor the lift is on) -> (floor pressed -> frames of travel, direction)
ELE_TRIPS = {
    "ground": (((880.0, 940.0), 425, -1), ((2180.0, 2240.0), 850, -1)),
    "first": (((-420.0, -360.0), 425, +1), ((2180.0, 2240.0), 425, -1)),
    "second": (((-420.0, -360.0), 850, +1), ((880.0, 940.0), 425, +1)),
}


def _t(m: mat4, x: float, y: float, z: float) -> mat4:
    return glm.translate(m, vec3(x, y, z))


def near_mall_door(x: float, y: float, z: float) -> bool:
    return -3440.0 <= z < -2260.0 and -5060.0 <= x < -3960.0 and -391.5 <= y < -370.0


class MovingParts:
    def __init__(self, renderer: Renderer):
        self.r = renderer
        models = renderer.scene.models
        self._base = {
            name: list(models[name])
            for name in (
                N.MALL_DOOR,
                N.ESCALATOR,
                N.ESCALATOR2,
                N.BUTTOMS,
                N.ELEVATOR_INSIDE,
                N.ELEVATOR_BODY,
                N.ELEVATOR_DOOR,
            )
        }
        self.frames = 0.0  # frames to simulate this render, set by begin_frame
        self.events: list[tuple[str, vec3]] = []  # one-shot sound cues for the audio layer
        # mall door
        self.door_cnt = float(DOOR_FRAMES)  # 90 = shut, 0 = fully open
        # escalators
        self._esc = list(self._base[N.ESCALATOR])
        self._esc2 = list(self._base[N.ESCALATOR2])
        self._esc_offset = 0.0  # frames of belt travel since the last wrap
        self._esc_until_wrap = float(ESC_FIRST_SHIFT)
        self.esc_down_left = 0.0
        self.esc_up_left = 0.0
        # elevator
        self.ele_door_cnt = 0.0  # > 0 closing, < 0 opening
        self.ele_travel = 0.0  # frames of travel left
        self.ele_dir = 0
        self.ele_door_closed = 0.0  # frames the doors have been closing (0 = open)
        self.ele_lift = 0.0  # frames travelled upwards (negative = down)

    # --- frame bookkeeping -----------------------------------------------------------------
    def begin_frame(self, dt: float) -> None:
        self.frames = min(max(dt, 0.0), MAX_DT) * FPS
        self.events.clear()

    def _upload(self, name: str, matrices: list[mat4]) -> None:
        mesh = self.r.meshes.get(name)
        if mesh is not None:
            mesh.set_instances(matrices)

    # --- car ------------------------------------------------------------------------------
    def move_car(self, camera: Camera) -> None:
        """``moveTheCar``: place the car model at the driven position and heading."""
        m = glm.translate(mat4(1.0), camera.car_position)
        m = glm.rotate(m, glm.radians(-90.0), vec3(1.0, 0.0, 0.0))
        m = glm.rotate(m, glm.radians(-90.0), vec3(0.0, 0.0, 1.0))
        m = glm.rotate(m, camera.angle, vec3(0.0, 0.0, 1.0))
        m = glm.scale(m, vec3(600.0))
        model = self.r.models.get(N.CAR1)
        if model is not None:
            model.set_instances([m])

    # --- mall door ------------------------------------------------------------------------
    def mall_door(self, x: float, y: float, z: float) -> None:
        near = near_mall_door(x, y, z)
        before = self.door_cnt
        if near and before > 0:
            self.door_cnt = max(0.0, before - self.frames)
        elif not near and before < DOOR_FRAMES:
            self.door_cnt = min(float(DOOR_FRAMES), before + self.frames)
        else:
            return
        if before > 89 >= self.door_cnt:
            self.events.append(("mall_door_open", MALL_DOOR_POSITION))
        if before > 30 >= self.door_cnt:
            self.events.append(("mall_door_chime", MALL_CHIME_POSITION))
        shift = (DOOR_FRAMES - self.door_cnt) * DOOR_STEP
        left, right = self._base[N.MALL_DOOR][:2]
        self._upload(N.MALL_DOOR, [_t(left, shift, 0.0, 0.0), _t(right, -shift, 0.0, 0.0)])

    # --- escalators -----------------------------------------------------------------------
    def tick_escalator(self) -> None:
        """Advance the belts: translate every step, and wrap the belt when a period is complete."""
        left = self.frames
        while left > EPS:
            if self._esc_until_wrap <= EPS:  # the wrap happens at the start of the next frame
                self._wrap_belts()
                self._esc_until_wrap = float(ESC_PERIOD)
            step = min(left, self._esc_until_wrap)
            self._esc_offset += step
            self._esc_until_wrap -= step
            left -= step

    def _wrap_belts(self) -> None:
        """``cntEsc == 0``: the last step is replaced by a fresh one at the other end of the belt."""
        up = self._belt(self._esc, ESC_STEP)
        fresh = glm.scale(glm.translate(mat4(1.0), vec3(470.0, 320.0, 3000.0)), vec3(0.1, 0.1, 0.6))
        self._esc = up[1:36] + [fresh]
        down = self._belt(self._esc2, -ESC_STEP)
        fresh2 = glm.scale(glm.translate(mat4(1.0), vec3(-1500.0, -970.0, 4000.0)), vec3(0.1, 0.1, 0.6))
        self._esc2 = [fresh2] + down[0:35]
        self._esc_offset = 0.0

    def _belt(self, steps: list[mat4], delta: vec3) -> list[mat4]:
        return [glm.translate(m, delta * self._esc_offset) for m in steps]

    def turn_esc_on(self) -> None:
        self._upload(N.ESCALATOR, self._belt(self._esc, ESC_STEP))

    def turn_esc2_on(self) -> None:
        self._upload(N.ESCALATOR2, self._belt(self._esc2, -ESC_STEP))

    def escalator_down(self, c: Controller, x: float, y: float, z: float) -> None:
        """Ride the down escalator for 400 frames once the player steps on it."""
        if self.esc_down_left > 0:
            n = min(self.frames, self.esc_down_left)
            self.esc_down_left -= n
            c.camera.position -= ESC_RIDE_STEP * n
        elif 880.0 < y < 940.0 and 370.8 < x < 400.0 and 2880.0 < z < 3096.0:
            self.esc_down_left = float(ESC_RIDE_FRAMES)

    def escalator_up(self, c: Controller, x: float, y: float, z: float) -> None:
        if self.esc_up_left > 0:
            n = min(self.frames, self.esc_up_left)
            self.esc_up_left -= n
            c.camera.position += ESC_RIDE_STEP * n
        elif -420.0 < y < -360.0 and -1555.0 < x < -1510.0 and 3866.0 < z < 4040.0:
            self.esc_up_left = float(ESC_RIDE_FRAMES)

    # --- elevator -------------------------------------------------------------------------
    def handle_elevator(self, c: Controller, cam_y: float) -> None:
        """``handleElevator``: doors close, the cabin travels, doors open, one phase at a time."""
        left = self.frames
        changed = False
        while left > EPS:
            if self.ele_door_cnt < 0:  # opening
                n = min(left, -self.ele_door_cnt)
                self.ele_door_cnt += n
                self.ele_door_closed -= n
                if self.ele_door_cnt > -EPS:
                    self.ele_door_cnt, self.ele_door_closed = 0.0, 0.0
            elif self.ele_travel > 0:
                if self.ele_door_cnt > 0:  # closing
                    n = min(left, self.ele_door_cnt)
                    self.ele_door_cnt -= n
                    self.ele_door_closed += n
                else:  # moving
                    n = min(left, self.ele_travel)
                    self.ele_travel -= n
                    self.ele_lift += self.ele_dir * n
                    c.camera.position.y += self.ele_dir * ELE_CAMERA_STEP * n
                    if self.ele_travel <= EPS:
                        self.ele_travel = 0.0
                        self.ele_door_cnt = -float(ELE_DOOR_FRAMES)
            else:
                if not self._start_trip(c, cam_y):
                    break
                n = min(left, 1.0)
            left -= n
            changed = True
        if changed:
            self._upload_elevator()

    def _start_trip(self, c: Controller, cam_y: float) -> bool:
        pressed = (
            "ground" if c.ground_floor else "first" if c.first_floor else "second" if c.second_floor else None
        )
        if pressed is None:
            return False
        for (low, high), frames, direction in ELE_TRIPS[pressed]:
            if low < cam_y < high:
                self.ele_travel = float(frames)
                self.ele_dir = direction
                self.ele_door_cnt = float(ELE_DOOR_FRAMES)
                return True
        return False

    def _upload_elevator(self) -> None:
        base = self._base
        k = self.ele_door_closed * ELE_DOOR_STEP
        doors = [_t(m, 0.0, 0.0, k if i % 2 == 0 else -k) for i, m in enumerate(base[N.ELEVATOR_DOOR])]
        lift = ELE_LIFT_STEP * self.ele_lift
        body = base[N.ELEVATOR_BODY]
        self._upload(N.ELEVATOR_DOOR, doors)
        self._upload(N.BUTTOMS, [_t(base[N.BUTTOMS][0], 0.0, lift, 0.0)])
        self._upload(N.ELEVATOR_INSIDE, [_t(base[N.ELEVATOR_INSIDE][0], 0.0, lift / 8.1, 0.0)])
        self._upload(
            N.ELEVATOR_BODY,
            [_t(body[0], 0.0, lift / 0.2, 0.0), _t(body[1], 0.0, lift / 3.0, 0.0)],
        )
