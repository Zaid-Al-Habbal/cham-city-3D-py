"""Instanced mesh: one geometry, a per-instance model matrix at locations 3 to 6."""

from __future__ import annotations

import moderngl
from pyglm import glm

from ..geometry.data import Geometry


class Mesh:
    """GPU buffers for a :class:`Geometry` plus an instance buffer.

    Attribute layout matches ``mainShader.vs`` and ``reflectionShader.vs``: position (0), normal (1),
    uv (2), then ``mat4 aInstanceModel`` (3-6) with divisor 1. A ModernGL vertex array is tied to one
    program, so a mesh keeps one array per program it is drawn with; the buffers are shared. ``draw``
    mirrors ``glDrawElementsInstanced``: ``count`` indices starting at index ``first``.
    """

    def __init__(self, ctx: moderngl.Context, program: moderngl.Program | None, geometry: Geometry):
        self.ctx = ctx
        self.geometry = geometry
        self.vbo = ctx.buffer(geometry.vertex_bytes())
        self.ibo = ctx.buffer(geometry.index_bytes())
        self.instances = ctx.buffer(reserve=64, dynamic=True)
        self.instance_count = 0
        self._vaos: dict[int, moderngl.VertexArray] = {}
        if program is not None:
            self.vao_for(program)

    def vao_for(self, program: moderngl.Program) -> moderngl.VertexArray:
        vao = self._vaos.get(id(program))
        if vao is None:
            vao = self.ctx.vertex_array(
                program,
                [
                    (self.vbo, "3f 3f 2f", "aPos", "aNormal", "aTexCoords"),
                    (self.instances, "16f/i", "aInstanceModel"),
                ],
                index_buffer=self.ibo,
                index_element_size=4,
            )
            self._vaos[id(program)] = vao
        return vao

    def set_instances(self, matrices) -> None:
        """Upload model matrices in place (no buffer re-creation per frame)."""
        data = b"".join(m.to_bytes() for m in matrices)
        if len(data) > self.instances.size:
            self.instances.orphan(len(data))
        if data:
            self.instances.write(data)
        self.instance_count = len(matrices)

    def draw(self, count: int | None = None, first: int = 0, program: moderngl.Program | None = None) -> None:
        if self.instance_count == 0:
            return
        if program is None:
            if not self._vaos:
                raise RuntimeError("Mesh.draw needs a program")
            vao = next(iter(self._vaos.values()))
        else:
            vao = self.vao_for(program)
        n = self.geometry.index_count - first if count is None else count
        vao.render(moderngl.TRIANGLES, vertices=n, first=first, instances=self.instance_count)

    def release(self) -> None:
        for vao in self._vaos.values():
            vao.release()
        for obj in (self.vbo, self.ibo, self.instances):
            obj.release()


def to_bytes(matrices: list[glm.mat4]) -> bytes:
    return b"".join(m.to_bytes() for m in matrices)
