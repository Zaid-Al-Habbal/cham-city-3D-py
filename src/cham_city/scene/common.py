"""Shared helpers for the generated scene modules."""

from __future__ import annotations

from collections.abc import Iterator

from pyglm import glm

IDENTITY = glm.mat4(1.0)
X = glm.vec3(1.0, 0.0, 0.0)
Y = glm.vec3(0.0, 1.0, 0.0)
Z = glm.vec3(0.0, 0.0, 1.0)


def frange(start: float, stop: float, step: float) -> Iterator[float]:
    """Counting loop with a float variable: ``for (float i = a; i < b; i += s)``."""
    i = start
    while i < stop:
        yield i
        i += step
