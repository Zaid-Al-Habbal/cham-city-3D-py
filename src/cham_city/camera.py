"""Free-fly camera (port of ``camera.h``). Driving mode is added with the car system."""

from __future__ import annotations

import math

from pyglm import glm

from . import config


class Camera:
    def __init__(self, position=config.START_POSITION, yaw: float = config.YAW, pitch: float = config.PITCH):
        self.position = glm.vec3(*position)
        self.world_up = glm.vec3(0.0, 1.0, 0.0)
        self.yaw, self.pitch = yaw, pitch
        self.movement_speed = config.SPEED
        self.sensitivity = config.SENSITIVITY
        self.zoom = config.FOV_DEGREES
        self.running = False
        self.fly = False
        self._update_vectors()

    def view_matrix(self) -> glm.mat4:
        return glm.lookAt(self.position, self.position + self.front, self.up)

    def move(self, forward: float, strafe: float, dt: float) -> None:
        """Move along the view direction and the right vector (inputs in -1..1)."""
        speed = self.movement_speed * (config.RUN_MULTIPLIER if self.running else 1.0) * dt
        level = self.position.y
        self.position += self.front * (forward * speed) + self.right * (strafe * speed)
        if not self.fly:
            self.position.y = level

    def look(self, dx: float, dy: float) -> None:
        self.yaw += dx * self.sensitivity
        self.pitch = max(-89.0, min(89.0, self.pitch + dy * self.sensitivity))
        self._update_vectors()

    def scroll(self, dy: float) -> None:
        self.zoom = max(1.0, min(45.0, self.zoom - dy))

    def _update_vectors(self) -> None:
        yaw, pitch = math.radians(self.yaw), math.radians(self.pitch)
        self.front = glm.normalize(
            glm.vec3(math.cos(yaw) * math.cos(pitch), math.sin(pitch), math.sin(yaw) * math.cos(pitch))
        )
        self.right = glm.normalize(glm.cross(self.front, self.world_up))
        self.up = glm.normalize(glm.cross(self.right, self.front))
