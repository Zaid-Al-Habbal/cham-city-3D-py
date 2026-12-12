"""Scene area: mall floor (converted from Scene.cpp by tools/port_scene.py)."""

from __future__ import annotations

from pyglm.glm import scale, translate, vec3

from ..geometry import cubesphere
from .builder import SceneBuilder
from .common import IDENTITY
from .names import (
    GROUND,
)


def build(scene: SceneBuilder) -> None:
    cubes, models = scene.cubes, scene.models
    # INSIDE THE MALL:::::::

    # GROUND:
    cubes[GROUND] = cubesphere(5000.0, 1, False)
    m = IDENTITY
    m = translate(m, vec3(-4950.0, -965.0, 3860.0))
    m = scale(m, vec3(2.7, 0.01, 2.3))
    models[GROUND].append(m)
    scene.cube_buffers(GROUND)
