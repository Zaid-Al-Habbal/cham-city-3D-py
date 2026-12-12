"""Scene area: vehicles (converted from Scene.cpp by tools/port_scene.py)."""

from __future__ import annotations

from pyglm.glm import radians, rotate, scale, translate, vec3

from .builder import SceneBuilder
from .common import IDENTITY, X, Y, Z
from .names import (
    CAR1,
    CAR2,
)


def build(scene: SceneBuilder) -> None:
    models = scene.models
    # CAR1:
    scene.load_model(CAR1, "car1")
    m = IDENTITY
    m = translate(m, vec3(8000.0, -900.0, -14300.0))
    m = rotate(m, radians(-90.0), X)
    m = rotate(m, radians(-90.0), Z)
    m = scale(m, vec3(600.0, 600.0, 600.0))
    models[CAR1].append(m)
    scene.resize_instances(CAR1, 1)
    scene.model_buffers(CAR1)

    # CAR2:
    scene.load_model(CAR2, "car2")
    m = IDENTITY
    m = translate(m, vec3(-3000.0, -850.0, -14300.0))
    m = rotate(m, radians(90.0), Y)
    m = scale(m, vec3(600.0, 600.0, 600.0))
    models[CAR2].append(m)
    for i in range(0, 5):
        m = IDENTITY
        m = translate(m, vec3(-3000.0 - (4000.0 * (i + 1)), -850.0, -14300.0))
        m = rotate(m, radians(90.0), Y)
        m = scale(m, vec3(600.0, 600.0, 600.0))
        models[CAR2].append(m)
    scene.model_buffers(CAR2)
