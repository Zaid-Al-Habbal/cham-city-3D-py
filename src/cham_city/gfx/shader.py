"""Shader program loading with a uniform setter that tolerates missing names.

The C++ code calls ``glUniform*`` on locations that may be -1 (driver optimised
away, or mistyped). OpenGL ignores those silently; ModernGL raises ``KeyError``.
:class:`Shader` keeps the OpenGL behaviour.
"""

from __future__ import annotations

from pathlib import Path

import moderngl
from pyglm import glm

from ..config import SHADER_DIR


class Shader:
    def __init__(self, ctx: moderngl.Context, vertex: str, fragment: str, shader_dir: Path = SHADER_DIR):
        self.name = vertex.rsplit(".", 1)[0]
        self.program = ctx.program(
            vertex_shader=(shader_dir / vertex).read_text(),
            fragment_shader=(shader_dir / fragment).read_text(),
        )

    def set(self, name: str, value) -> bool:
        """Set a uniform; return False (and do nothing) if the name does not exist."""
        try:
            uniform = self.program[name]
        except KeyError:
            return False
        if isinstance(value, glm.mat4 | glm.mat3 | glm.vec2 | glm.vec3 | glm.vec4):
            uniform.write(value.to_bytes())
        else:
            uniform.value = value
        return True

    def __contains__(self, name: str) -> bool:
        return name in self.program
