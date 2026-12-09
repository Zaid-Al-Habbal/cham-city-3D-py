"""Instanced mesh: one geometry, a per-instance model matrix at locations 3 to 6."""

from __future__ import annotations

import moderngl
import numpy as np
from pyglm import glm

from ..geometry.data import Geometry


class Mesh:
    """GPU buffers for a :class:`Geometry` plus a growable instance buffer.

    Attribute layout matches ``mainShader.vs``: position (0), normal (1), uv (2),
    then ``mat4 aInstanceModel`` (3-6) with divisor 1. ``draw`` mirrors the C++
    ``draw(name, count, offset)`` call: ``count`` indices starting at index ``first``.
    """

    def __init__(self, ctx: moderngl.Context, program: moderngl.Program, geometry: Geometry):
        self.ctx = ctx
        self.geometry = geometry
        self.vbo = ctx.buffer(geometry.vertex_bytes())
        self.ibo = ctx.buffer(geometry.index_bytes())
        self.instances = ctx.buffer(reserve=64, dynamic=True)
        self.instance_count = 0
        self.vao = ctx.vertex_array(
            program,
            [
                (self.vbo, "3f 3f 2f", "aPos", "aNormal", "aTexCoords"),
                (self.instances, "16f/i", "aInstanceModel"),
            ],
            index_buffer=self.ibo,
            index_element_size=4,
        )

    def set_instances(self, matrices: list[glm.mat4]) -> None:
        """Upload model matrices in place (no buffer re-creation per frame)."""
        data = b"".join(m.to_bytes() for m in matrices)
        if len(data) > self.instances.size:
            self.instances.orphan(len(data))
        if data:
            self.instances.write(data)
        self.instance_count = len(matrices)

    def draw(self, count: int | None = None, first: int = 0) -> None:
        if self.instance_count == 0:
            return
        n = self.geometry.index_count - first if count is None else count
        self.vao.render(moderngl.TRIANGLES, vertices=n, first=first, instances=self.instance_count)

    def release(self) -> None:
        for obj in (self.vao, self.vbo, self.ibo, self.instances):
            obj.release()


def mat4_array(matrices: list[glm.mat4]) -> np.ndarray:
    return np.frombuffer(b"".join(m.to_bytes() for m in matrices), dtype=np.float32).reshape(-1, 16)
