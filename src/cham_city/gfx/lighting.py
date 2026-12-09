"""Light uniforms, same values as ``Light.cpp`` (directional, up to 8 point lights, one spot)."""

from __future__ import annotations

from dataclasses import dataclass, field

from pyglm import glm

from .shader import Shader


@dataclass
class Lighting:
    enable_dir: bool = True
    num_points: int = 0
    enable_spot: bool = False
    dir_color: glm.vec3 = field(default_factory=lambda: glm.vec3(1.0, 0.95, 0.9))
    dir_direction: glm.vec3 = field(default_factory=lambda: glm.vec3(-470.0, -1205.6, 12181.2))
    dir_specular: glm.vec3 = field(default_factory=lambda: glm.vec3(0.5))
    point_position: list[glm.vec3] = field(
        default_factory=lambda: [glm.vec3(0.7, 0.2, 2.0) for _ in range(8)]
    )
    point_color: list[glm.vec3] = field(default_factory=lambda: [glm.vec3(1.0) for _ in range(8)])
    point_specular: glm.vec3 = field(default_factory=lambda: glm.vec3(0.6))
    point_constant: float = 1.0
    point_linear: float = 0.12 * 0.0014
    point_quadratic: float = 0.0000005 * 0.000007
    spot_color: glm.vec3 = field(default_factory=lambda: glm.vec3(0.0, 0.0, 1.0))
    spot_position: glm.vec3 = field(default_factory=lambda: glm.vec3(1433.98, 1437.68, -7595.11))
    spot_direction: glm.vec3 = field(default_factory=lambda: glm.vec3(1433.98, 2437.68, -7595.11))
    spot_cutoff_deg: float = 12.5
    spot_outer_cutoff_deg: float = 30.5

    def apply(self, shader: Shader) -> None:
        """Write every light uniform. Call again after changing any value."""
        shader.set("enableDir", self.enable_dir)
        if self.enable_dir:
            diffuse = self.dir_color * 0.8
            shader.set("dirLight.direction", self.dir_direction)
            shader.set("dirLight.specular", self.dir_specular)
            shader.set("dirLight.ambient", diffuse)
            shader.set("dirLight.diffuse", diffuse)
        shader.set("numOfPoints", self.num_points)
        for i in range(self.num_points):
            diffuse = self.point_color[i] * 0.8
            prefix = f"pointLights[{i}]"
            shader.set(f"{prefix}.position", self.point_position[i])
            shader.set(f"{prefix}.ambient", diffuse * 0.2)
            shader.set(f"{prefix}.diffuse", diffuse)
            shader.set(f"{prefix}.specular", self.point_specular)
            shader.set(f"{prefix}.constant", self.point_constant)
            shader.set(f"{prefix}.linear", self.point_linear)
            shader.set(f"{prefix}.quadratic", self.point_quadratic)
        shader.set("enableSpot", self.enable_spot)
        if self.enable_spot:
            diffuse = self.spot_color * 0.8
            shader.set("spotLight.position", self.spot_position)
            shader.set("spotLight.direction", self.spot_direction)
            shader.set("spotLight.ambient", diffuse * 0.2)
            shader.set("spotLight.diffuse", diffuse)
            shader.set("spotLight.specular", glm.vec3(1.0))
            shader.set("spotLight.constant", 1.0)
            shader.set("spotLight.linear", 0.09)
            shader.set("spotLight.quadratic", 0.032)
            shader.set("spotLight.cutOff", glm.cos(glm.radians(self.spot_cutoff_deg)))
            shader.set("spotLight.outerCutOff", glm.cos(glm.radians(self.spot_outer_cutoff_deg)))
