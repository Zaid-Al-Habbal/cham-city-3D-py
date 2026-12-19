"""Input handling and global state (port of ``Controller.cpp``)."""

from __future__ import annotations

import pygame

from .camera import Camera, Move

ELEVATOR_BUTTONS = {pygame.K_0: "ground", pygame.K_1: "first", pygame.K_2: "second"}


class Controller:
    def __init__(self) -> None:
        self.camera = Camera()
        self.is_night = False
        self.cam_fly = False
        # elevator buttons held this frame while inside the cabin (the trip state is in MovingParts)
        self.ground_floor = self.first_floor = self.second_floor = False
        self.moved = False
        self.step_clock = 0.0  # frames (at 60 fps) of walking since the last footstep
        self.footstep = False  # true for the one frame a footstep sound is due
        self._step_played = False
        self.should_close = False
        self._prev_x = 0.0
        self._mouse_ready = False

    # --- events ---------------------------------------------------------------------
    def handle_event(self, event: pygame.event.Event) -> None:
        if event.type == pygame.QUIT:
            self.should_close = True
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                self.is_night = not self.is_night
            elif event.button == 3:
                self.cam_fly = not self.cam_fly
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
            self.camera.in_driving_mode = not self.camera.in_driving_mode
        elif event.type == pygame.MOUSEWHEEL:
            self.camera.process_mouse_scroll(event.y)

    # --- per frame --------------------------------------------------------------------
    def process_input(self, dt: float) -> None:
        keys = pygame.key.get_pressed()
        cam = self.camera
        self.moved = False
        shift = keys[pygame.K_LSHIFT] or keys[pygame.K_RSHIFT]
        cam.is_running = bool(shift) and not cam.in_driving_mode
        if keys[pygame.K_ESCAPE]:
            self.should_close = True
        for key, move in (
            (pygame.K_w, Move.FORWARD),
            (pygame.K_s, Move.BACKWARD),
            (pygame.K_a, Move.LEFT),
            (pygame.K_d, Move.RIGHT),
        ):
            if keys[key]:
                self.moved = True
                cam.process_keyboard(move, dt)
        self.footstep = False
        if self.moved:
            # The C++ counted frames: a step sound at the 30th and then every 31st frame of walking.
            self.step_clock += dt * 60.0
            if self.step_clock >= 30.0 and not self._step_played:
                self.footstep = self._step_played = True
            if self.step_clock >= 31.0:
                self.step_clock -= 31.0
                self._step_played = False
        self._elevator_buttons(keys)
        self._restaurant_stairs()
        cam.fly = self.cam_fly

    def mouse_look(self, dx: float, dy: float) -> None:
        """Relative mouse motion in window pixels (y grows downwards)."""
        if not self._mouse_ready:  # first sample is discarded, like `firstMouse`
            self._mouse_ready = True
            return
        self.camera.process_mouse_movement(dx, -dy)

    # --- helpers ----------------------------------------------------------------------
    @staticmethod
    def in_elevator(x: float, z: float) -> bool:
        return -9750.0 <= x < -9402.0 and 3120.0 <= z <= 3860.0

    def _elevator_buttons(self, keys) -> None:
        pos = self.camera.position
        pressed = self.in_elevator(pos.x, pos.z)
        self.ground_floor = bool(keys[pygame.K_0]) and pressed
        self.first_floor = bool(keys[pygame.K_1]) and pressed
        self.second_floor = bool(keys[pygame.K_2]) and pressed

    def _restaurant_stairs(self) -> None:
        pos = self.camera.position
        if 2200 < pos.x < 2700:
            if pos.x < self._prev_x and pos.y >= -372.0 and -1344.0 <= pos.z <= -772.0:
                pos.y -= 20.0  # going down the restaurant stairs
            elif pos.x > self._prev_x and pos.y < -130.0 and -1344.0 <= pos.z <= -772.0:
                pos.y += 20.0  # going up
        self._prev_x = pos.x
