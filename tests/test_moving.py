"""Moving parts against a frame-by-frame transcription of the C++ (``Renderer.cpp``) at 60 fps."""

from __future__ import annotations

from types import SimpleNamespace

import pytest
from pyglm import glm
from pyglm.glm import mat4, vec3

from cham_city.camera import Camera
from cham_city.render.moving import MovingParts, near_mall_door
from cham_city.scene import build_scene
from cham_city.scene import names as N


class FakeMesh:
    def __init__(self):
        self.matrices: list[mat4] = []

    def set_instances(self, matrices):
        self.matrices = list(matrices)


@pytest.fixture(scope="module")
def scene():
    return build_scene()


@pytest.fixture
def parts(scene):
    meshes = {name: FakeMesh() for name in (N.MALL_DOOR, N.ESCALATOR, N.ESCALATOR2, N.BUTTOMS)}
    meshes.update({name: FakeMesh() for name in (N.ELEVATOR_INSIDE, N.ELEVATOR_BODY, N.ELEVATOR_DOOR)})
    renderer = SimpleNamespace(scene=scene, meshes=meshes, models={})
    return MovingParts(renderer)


def close(a: list[mat4], b: list[mat4], tol: float = 1e-3) -> bool:
    return len(a) == len(b) and all(
        abs(x - y) <= tol * max(1.0, abs(x), abs(y))
        for m, n in zip(a, b, strict=True)
        for u, v in zip(m, n, strict=True)
        for x, y in zip(u, v, strict=True)
    )


def controller(**flags):
    return SimpleNamespace(
        camera=Camera(), ground_floor=False, first_floor=False, second_floor=False, **flags
    )


# --- escalators ------------------------------------------------------------------------------
def reference_escalators(scene, frames: int):
    """``turnEscOn`` / ``turnEsc2On`` once per frame, with ``cntEsc`` counting down from 55."""
    esc, esc2 = list(scene.models[N.ESCALATOR]), list(scene.models[N.ESCALATOR2])
    cnt = 55
    for _ in range(frames):
        cnt -= 1
        if cnt == -1:
            cnt = 54
        if cnt == 0:
            cur = esc[1:36]
            app = glm.scale(glm.translate(mat4(1.0), vec3(470.0, 320.0, 3000.0)), vec3(0.1, 0.1, 0.6))
            esc = cur[:35] + [app]
            cur2 = esc2[:35]
            app2 = glm.scale(glm.translate(mat4(1.0), vec3(-1500.0, -970.0, 4000.0)), vec3(0.1, 0.1, 0.6))
            esc2 = [app2] + cur2
        esc = [glm.translate(m, vec3(-10.0, -6.5, 0.0)) for m in esc]
        esc2 = [glm.translate(m, vec3(10.0, 6.5, 0.0)) for m in esc2]
    return esc, esc2


def run_escalators(parts, frames: int, dt: float):
    steps = round(frames * (1 / 60) / dt)
    for _ in range(steps):
        parts.begin_frame(dt)
        parts.tick_escalator()
        parts.turn_esc_on()
        parts.turn_esc2_on()
    return parts.r.meshes[N.ESCALATOR].matrices, parts.r.meshes[N.ESCALATOR2].matrices


@pytest.mark.parametrize("frames", [1, 30, 54, 55, 56, 110, 111, 250])
def test_escalators_match_cpp_at_60_fps(scene, parts, frames):
    want = reference_escalators(scene, frames)
    got = run_escalators(parts, frames, 1 / 60)
    assert close(got[0], want[0]) and close(got[1], want[1])


@pytest.mark.parametrize("dt", [1 / 30, 1 / 120, 1 / 144, 1 / 75])
def test_escalators_are_frame_rate_independent(scene, parts, dt):
    frames = 300  # five seconds, divisible by every rate above
    want = reference_escalators(scene, frames)
    got = run_escalators(parts, frames, dt)
    assert close(got[0], want[0], 2e-3) and close(got[1], want[1], 2e-3)


def test_escalator_rider_moves_400_frames(parts):
    c = controller()
    c.camera.position = vec3(380.0, 910.0, 3000.0)
    start = vec3(c.camera.position)
    for _ in range(500):
        parts.begin_frame(1 / 60)
        pos = c.camera.position
        parts.escalator_down(c, pos.x, pos.y, pos.z)
    moved = c.camera.position - start
    assert moved.x == pytest.approx(-2000.0, abs=0.1) and moved.y == pytest.approx(-1300.0, abs=0.1)


def test_escalator_rider_distance_is_frame_rate_independent(parts):
    c = controller()
    c.camera.position = vec3(-1530.0, -371.0, 3900.0)
    start = vec3(c.camera.position)
    for _ in range(300):
        parts.begin_frame(1 / 30)
        pos = c.camera.position
        parts.escalator_up(c, pos.x, pos.y, pos.z)
    assert (c.camera.position - start).x == pytest.approx(2000.0, abs=0.1)


# --- mall door -------------------------------------------------------------------------------
NEAR_DOOR = (-4500.0, -380.0, -2800.0)


def test_near_mall_door_box():
    assert near_mall_door(*NEAR_DOOR)
    assert not near_mall_door(0.0, -380.0, 0.0)


def test_mall_door_opens_then_closes_with_sounds(scene, parts):
    base = scene.models[N.MALL_DOOR]
    events = []
    for _ in range(100):
        parts.begin_frame(1 / 60)
        parts.mall_door(*NEAR_DOOR)
        events += [name for name, _ in parts.events]
    left, right = parts.r.meshes[N.MALL_DOOR].matrices
    assert close(
        [left, right], [glm.translate(base[0], vec3(900, 0, 0)), glm.translate(base[1], vec3(-900, 0, 0))]
    )
    assert events == ["mall_door_open", "mall_door_chime"]
    for _ in range(100):
        parts.begin_frame(1 / 60)
        parts.mall_door(0.0, 0.0, 0.0)
    assert close(parts.r.meshes[N.MALL_DOOR].matrices, list(base[:2]))


# --- elevator --------------------------------------------------------------------------------
def reference_elevator(scene, cam_y: float, floor: str, frames: int):
    """``handleElevator`` with integer frame counters; the button is held on the first frame only."""
    base = {
        k: list(scene.models[k]) for k in (N.BUTTOMS, N.ELEVATOR_INSIDE, N.ELEVATOR_BODY, N.ELEVATOR_DOOR)
    }
    cam = Camera()
    cam.position = vec3(0.0, cam_y, 0.0)
    cnt = {"door": 0, "travel": 0, "dir": 0}
    trips = {
        "first": {(-420.0, -360.0): (425, 1)},
        "ground": {(880.0, 940.0): (425, -1)},
        "second": {(-420.0, -360.0): (850, 1)},
    }
    for frame in range(frames):
        pressed = floor if frame == 0 else None
        y = cam.position.y
        if cnt["door"] < 0:
            cnt["door"] += 1
            for i in range(6):
                base[N.ELEVATOR_DOOR][i] = glm.translate(
                    base[N.ELEVATOR_DOOR][i], vec3(0, 0, -1.05 if i % 2 == 0 else 1.05)
                )
        elif cnt["travel"]:
            if cnt["door"]:
                cnt["door"] -= 1
                for i in range(6):
                    base[N.ELEVATOR_DOOR][i] = glm.translate(
                        base[N.ELEVATOR_DOOR][i], vec3(0, 0, 1.05 if i % 2 == 0 else -1.05)
                    )
            else:
                total = cnt["travel"]
                cnt["travel"] -= 1
                s = cnt["dir"] * 3.0
                base[N.BUTTOMS][0] = glm.translate(base[N.BUTTOMS][0], vec3(0, s, 0))
                base[N.ELEVATOR_INSIDE][0] = glm.translate(base[N.ELEVATOR_INSIDE][0], vec3(0, s / 8.1, 0))
                base[N.ELEVATOR_BODY][0] = glm.translate(base[N.ELEVATOR_BODY][0], vec3(0, s / 0.2, 0))
                base[N.ELEVATOR_BODY][1] = glm.translate(base[N.ELEVATOR_BODY][1], vec3(0, s / 3.0, 0))
                cam.position.y += cnt["dir"] * 3.058
                if total == 1:
                    cnt["door"] = -90
        elif pressed:
            for (low, high), (n, d) in trips[pressed].items():
                if low < y < high:
                    cnt.update(travel=n, dir=d, door=90)
    return base, cam.position.y


def run_elevator(parts, cam_y: float, floor: str, frames: int, dt: float):
    c = controller()
    c.camera.position = vec3(0.0, cam_y, 0.0)
    steps = round(frames / 60 / dt)
    for step in range(steps):
        setattr(c, f"{floor}_floor", step == 0)
        parts.begin_frame(dt)
        parts.handle_elevator(c, c.camera.position.y)
    m = parts.r.meshes
    return {
        k: m[k].matrices for k in (N.BUTTOMS, N.ELEVATOR_INSIDE, N.ELEVATOR_BODY, N.ELEVATOR_DOOR)
    }, c.camera.position.y


@pytest.mark.parametrize("floor,cam_y", [("first", -371.344), ("second", -371.344)])
@pytest.mark.parametrize("dt", [1 / 60, 1 / 30, 1 / 120])
def test_elevator_trip_matches_cpp(scene, floor, cam_y, dt):
    frames = 1 + 90 + (850 if floor == "second" else 425) + 90 + 60
    renderer = SimpleNamespace(
        scene=scene,
        meshes={k: FakeMesh() for k in (N.BUTTOMS, N.ELEVATOR_INSIDE, N.ELEVATOR_BODY, N.ELEVATOR_DOOR)},
        models={},
    )
    parts = MovingParts(renderer)
    want, want_y = reference_elevator(scene, cam_y, floor, frames)
    got, got_y = run_elevator(parts, cam_y, floor, frames, dt)
    assert got_y == pytest.approx(want_y, abs=0.5)
    for key in want:
        assert close(got[key], want[key], 5e-3), key


def test_elevator_ignores_buttons_off_its_floor(scene, parts):
    got, y = run_elevator(parts, 100.0, "first", 60, 1 / 60)
    assert y == 100.0 and not got[N.BUTTOMS]


# --- car -------------------------------------------------------------------------------------
def test_car_matrix_follows_camera(parts):
    model = FakeMesh()
    parts.r.models[N.CAR1] = model
    cam = Camera()
    cam.car_position = vec3(100.0, -700.0, 50.0)
    cam.angle = 0.5
    parts.move_car(cam)
    (m,) = model.matrices
    assert vec3(m[3]) == cam.car_position
    assert glm.length(vec3(m[0])) == pytest.approx(600.0, rel=1e-4)


def test_car_turn_rate_is_one_value(parts):
    cam = Camera()
    cam.in_driving_mode = True
    before = glm.vec3(cam.car_direction)
    from cham_city.camera import Move

    cam.process_keyboard(Move.LEFT, 1.0)
    heading = glm.degrees(glm.acos(glm.dot(before, cam.car_direction)))
    assert heading == pytest.approx(30.0, abs=0.01)
    assert glm.degrees(cam.angle) == pytest.approx(30.0, abs=0.01)
