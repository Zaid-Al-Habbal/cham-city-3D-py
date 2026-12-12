"""Scene area: logo (converted from Scene.cpp by tools/port_scene.py)."""

from __future__ import annotations

from pyglm.glm import radians, rotate, scale, translate, vec3

from ..geometry import cubesphere
from .builder import SceneBuilder
from .common import IDENTITY, Y
from .names import (
    LOGO,
)


def build(scene: SceneBuilder) -> None:
    cubes, models = scene.cubes, scene.models
    # The logo:
    cubes[LOGO] = cubesphere(1500.0, 1, False)
    m = IDENTITY
    m = translate(m, vec3(-4500.0, 3300.0, -1200.0))
    m = rotate(m, radians(180.0), Y)
    m = scale(m, vec3(1.0, 0.8, 1.0))
    models[LOGO].append(m)
    for i in range(1, 40):
        m = IDENTITY
        m = translate(m, vec3(-4500.0, 3300.0, -1200.0 - (0.5 * i)))
        m = rotate(m, radians(180.0), Y)
        m = scale(m, vec3(1.0, 0.6, 1.5))
        models[LOGO].append(m)
    m = IDENTITY
    m = translate(m, vec3(2900.0, 3550.0, -1200.0))
    m = rotate(m, radians(90.0), Y)
    m = scale(m, vec3(1.0, 0.5, 1.0))
    models[LOGO].append(m)
    for i in range(1, 40):
        m = IDENTITY
        m = translate(m, vec3(2900.0 + (i * 0.5), 3550.0, -1200.0))
        m = rotate(m, radians(90.0), Y)
        m = scale(m, vec3(1.0, 0.5, 1.0))
        models[LOGO].append(m)

    scene.cube_buffers(LOGO)
