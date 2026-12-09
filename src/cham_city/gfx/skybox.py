"""Skybox drawn with the depth trick from ``skybox.vs`` (``gl_Position = pos.xyww``)."""

from __future__ import annotations

import moderngl
import numpy as np
from pyglm import glm

from .shader import Shader

# 36 vertices, copied from Skybox.cpp.
_VERTICES = np.array(
    [
        -1, 1, -1, -1, -1, -1, 1, -1, -1, 1, -1, -1, 1, 1, -1, -1, 1, -1,
        -1, -1, 1, -1, -1, -1, -1, 1, -1, -1, 1, -1, -1, 1, 1, -1, -1, 1,
        1, -1, -1, 1, -1, 1, 1, 1, 1, 1, 1, 1, 1, 1, -1, 1, -1, -1,
        -1, -1, 1, -1, 1, 1, 1, 1, 1, 1, 1, 1, 1, -1, 1, -1, -1, 1,
        -1, 1, -1, 1, 1, -1, 1, 1, 1, 1, 1, 1, -1, 1, 1, -1, 1, -1,
        -1, -1, -1, -1, -1, 1, 1, -1, -1, 1, -1, -1, -1, -1, 1, 1, -1, 1,
    ],
    dtype=np.float32,
)  # fmt: skip


class Skybox:
    def __init__(
        self,
        ctx: moderngl.Context,
        shader: Shader,
        morning: moderngl.TextureCube,
        evening: moderngl.TextureCube,
    ):
        self.ctx = ctx
        self.shader = shader
        self.morning, self.evening = morning, evening
        self.current = morning
        self.vbo = ctx.buffer(_VERTICES.tobytes())
        self.vao = ctx.vertex_array(shader.program, [(self.vbo, "3f", "aPos")])

    def set_environment(self, is_morning: bool) -> None:
        self.current = self.morning if is_morning else self.evening

    def draw(self, view: glm.mat4, projection: glm.mat4) -> None:
        self.ctx.depth_func = "<="
        self.shader.set("skybox", 0)
        self.shader.set("view", glm.mat4(glm.mat3(view)))  # drop the translation
        self.shader.set("projection", projection)
        self.current.use(0)
        self.vao.render(moderngl.TRIANGLES, vertices=36)
        self.ctx.depth_func = "<"
