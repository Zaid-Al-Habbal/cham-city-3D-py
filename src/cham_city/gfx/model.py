"""Baked model loading: a model is a list of meshes drawn in order."""

from __future__ import annotations

from pathlib import Path

import moderngl

from ..config import ASSET_DIR
from .glb import read_glb
from .mesh import Mesh


class Model:
    """All meshes of one baked GLB sharing one instance list (like ``Model`` in the C++)."""

    def __init__(self, ctx: moderngl.Context, program: moderngl.Program | None, path: str | Path):
        path = Path(path)
        if not path.is_absolute():
            path = ASSET_DIR / "models" / path
        self.meshes = [Mesh(ctx, program, m.geometry()) for m in read_glb(path)]

    def set_instances(self, matrices) -> None:
        for mesh in self.meshes:
            mesh.set_instances(matrices)

    def draw(self, start: int = 0, end: int | None = None, program: moderngl.Program | None = None) -> None:
        for mesh in self.meshes[start:end]:
            mesh.draw(program=program)
