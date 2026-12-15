"""Port of ``Light.cpp``: light state kept on the CPU and written to one shader's uniforms.

Like the original, changing a field does nothing until ``turn_on_point`` / ``turn_on_dir`` is called,
and uniforms keep their last value in the program. The spot light is never switched on in the C++
code, so it is not ported.
"""

from __future__ import annotations

from pyglm.glm import vec3

from .shader import Shader


class Light:
    def __init__(self, shader: Shader, enable_dir: bool, num_points: int, enable_spot: bool = False):
        self.shader = shader
        self.enable_dir = enable_dir
        self.num_points = num_points
        self.enable_spot = enable_spot
        # directional light
        self.dir_light_color = vec3(1.0, 0.95, 0.9)
        self.dir_light_direction = vec3(-470.0, -1205.6, 12181.2)
        self.dir_light_specular = vec3(0.5, 0.5, 0.5)
        self.dir_light_ambient = vec3(0.0)
        self.dir_light_diffuse = vec3(0.0)
        # point lights
        self.point_color = [vec3(1.0) for _ in range(8)]
        self.point_ambient = [vec3(0.0) for _ in range(8)]
        self.point_diffuse = [vec3(0.0) for _ in range(8)]
        self.point_specular = [vec3(0.6, 0.6, 0.6) for _ in range(8)]
        self.point_position = [vec3(0.7, 0.2, 2.0) for _ in range(8)]
        self.point_constant = [1.0] * 8
        self.point_linear = [0.12 * 0.0014] * 8
        self.point_quadratic = [0.0000005 * 0.000007] * 8
        self.view_pos = vec3(0.0)

        shader.set("enableDir", enable_dir)
        if enable_dir:
            self.turn_on_dir()
        shader.set("numOfPoints", num_points)
        self.turn_on_point()
        shader.set("enableSpot", enable_spot)

    def update(self, camera_pos: vec3, camera_front: vec3) -> None:
        self.view_pos = vec3(camera_pos)
        self.shader.set("viewPos", self.view_pos)

    def turn_on_dir(self) -> None:
        self.shader.set("enableDir", self.enable_dir)
        self.dir_light_diffuse = self.dir_light_color * vec3(0.8)
        self.dir_light_ambient = self.dir_light_color * vec3(0.8)
        self.shader.set("dirLight.direction", self.dir_light_direction)
        self.shader.set("dirLight.specular", self.dir_light_specular)
        self.shader.set("dirLight.ambient", self.dir_light_ambient)
        self.shader.set("dirLight.diffuse", self.dir_light_diffuse)

    def turn_on_point(self) -> None:
        self.shader.set("numOfPoints", self.num_points)
        for i in range(self.num_points):
            self.point_diffuse[i] = self.point_color[i] * vec3(0.8)
            self.point_ambient[i] = self.point_diffuse[i] * vec3(0.2)
        for i in range(self.num_points):
            prefix = f"pointLights[{i}]"
            self.shader.set(f"{prefix}.position", self.point_position[i])
            self.shader.set(f"{prefix}.ambient", self.point_ambient[i])
            self.shader.set(f"{prefix}.diffuse", self.point_diffuse[i])
            self.shader.set(f"{prefix}.specular", self.point_specular[i])
            self.shader.set(f"{prefix}.constant", self.point_constant[i])
            self.shader.set(f"{prefix}.linear", self.point_linear[i])
            self.shader.set(f"{prefix}.quadratic", self.point_quadratic[i])
