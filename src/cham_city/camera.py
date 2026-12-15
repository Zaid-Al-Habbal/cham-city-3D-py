"""Free-fly / walking / driving camera (port of ``camera.h``)."""

from __future__ import annotations

import math
from enum import Enum, auto

from pyglm import glm

from . import config

CAR_SPEED = 1200.0 * 4.0
CAR_ROTATION_SPEED = 1700.0  # degrees per second (the model angle only turns at 30)
GROUND_LEVEL = -371.344


class Move(Enum):
    FORWARD = auto()
    BACKWARD = auto()
    LEFT = auto()
    RIGHT = auto()


class Camera:
    def __init__(self, position=config.START_POSITION, yaw: float = config.YAW, pitch: float = config.PITCH):
        self.position = glm.vec3(*position)
        self.front = glm.vec3(0.0, 0.0, -1.0)
        self.world_up = glm.vec3(0.0, 1.0, 0.0)
        self.yaw, self.pitch = yaw, pitch
        self.movement_speed = config.SPEED
        self.mouse_sensitivity = config.SENSITIVITY
        self.zoom = config.FOV_DEGREES
        self.fly = False
        self.prev_state = False
        self.in_driving_mode = False
        self.is_running = False
        # car
        self.camera_offset = glm.vec3(0.0, 2500.0, -2000.0)
        self.car_position = glm.vec3(7864.24, -711.639, -14280.6)
        self.car_direction = glm.vec3(-1.0, 0.0, 0.0)
        self.angle = 0.0
        self._update_vectors()

    def view_matrix(self) -> glm.mat4:
        return glm.lookAt(self.position, self.position + self.front, self.up)

    @staticmethod
    def _rotate_around_y(vector: glm.vec3, degrees: float) -> glm.vec3:
        rotation = glm.rotate(glm.mat4(1.0), glm.radians(degrees), glm.vec3(0.0, 1.0, 0.0))
        return glm.vec3(rotation * glm.vec4(vector, 1.0))

    def process_keyboard(self, direction: Move, dt: float) -> None:
        if self.in_driving_mode:
            velocity = CAR_SPEED * dt
            if direction is Move.FORWARD:
                self.car_position += self.car_direction * velocity
            if direction is Move.BACKWARD:
                self.car_position -= self.car_direction * velocity
            # The C++ converts to radians twice (once here, once inside rotateAroundY), so the car
            # direction turns far slower than the model angle. Kept as is; see CHANGES.md.
            if direction is Move.LEFT:
                self.angle += glm.radians(30.0 * dt)
                self.car_direction = self._rotate_around_y(
                    self.car_direction, glm.radians(CAR_ROTATION_SPEED * dt)
                )
            if direction is Move.RIGHT:
                self.angle += glm.radians(-30.0 * dt)
                self.car_direction = self._rotate_around_y(
                    self.car_direction, glm.radians(-CAR_ROTATION_SPEED * dt)
                )
            self.position = self.car_position - glm.normalize(self.car_direction) * glm.length(
                self.camera_offset
            )
            self.position.y += self.camera_offset.y
            return

        speed = self.movement_speed * (config.RUN_MULTIPLIER if self.is_running else 1.0)
        velocity = speed * dt
        level = self.position.y
        if direction is Move.FORWARD:
            self.position += self.front * velocity
        if direction is Move.BACKWARD:
            self.position -= self.front * velocity
        if direction is Move.LEFT:
            self.position -= self.right * velocity
        if direction is Move.RIGHT:
            self.position += self.right * velocity
        if not self.fly:
            self.position.y = level
            if self.prev_state:
                self.position.y = GROUND_LEVEL
        self.prev_state = self.fly

    def process_mouse_movement(self, dx: float, dy: float) -> None:
        self.yaw += dx * self.mouse_sensitivity
        self.pitch = max(-89.0, min(89.0, self.pitch + dy * self.mouse_sensitivity))
        self._update_vectors()

    def process_mouse_scroll(self, dy: float) -> None:
        self.zoom = max(1.0, min(45.0, self.zoom - dy))

    def _update_vectors(self) -> None:
        yaw, pitch = math.radians(self.yaw), math.radians(self.pitch)
        self.front = glm.normalize(
            glm.vec3(math.cos(yaw) * math.cos(pitch), math.sin(pitch), math.sin(yaw) * math.cos(pitch))
        )
        self.right = glm.normalize(glm.cross(self.front, self.world_up))
        self.up = glm.normalize(glm.cross(self.right, self.front))
