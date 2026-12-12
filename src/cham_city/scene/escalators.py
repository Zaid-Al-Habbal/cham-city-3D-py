"""Scene area: escalators (converted from Scene.cpp by tools/port_scene.py)."""

from __future__ import annotations

from pyglm.glm import radians, rotate, scale, translate, vec3

from ..geometry import cubesphere
from .builder import SceneBuilder
from .common import IDENTITY, Z
from .names import (
    ESC_ARM,
    ESC_BASE,
    ESCALATOR,
    ESCALATOR2,
)


def build(scene: SceneBuilder) -> None:
    cubes, models = scene.cubes, scene.models
    # ESCALATOR:
    cubes[ESCALATOR] = cubesphere(500.0, 1, False)
    m = IDENTITY
    m = translate(m, vec3(-1500.0, -950.0, 3000.0))
    m = scale(m, vec3(0.1, 0.1, 0.6))
    models[ESCALATOR].append(m)
    for _ in range(0, 35):
        m = translate(m, vec3(567.0, 350.0, 0.0))
        models[ESCALATOR].append(m)
    scene.cube_buffers(ESCALATOR)

    # ESCALATOR2:
    cubes[ESCALATOR2] = cubesphere(500.0, 1, False)
    m = IDENTITY
    m = translate(m, vec3(-1500.0, -950.0, 4000.0))
    m = scale(m, vec3(0.1, 0.1, 0.6))
    models[ESCALATOR2].append(m)
    for _ in range(0, 35):
        m = translate(m, vec3(567.0, 350.0, 0.0))
        models[ESCALATOR2].append(m)
    scene.cube_buffers(ESCALATOR2)
    scene.resize_instances(ESCALATOR, 36)
    scene.resize_instances(ESCALATOR2, 36)

    # ESC_BASE:
    cubes[ESC_BASE] = cubesphere(500.0, 1, True)
    m = IDENTITY
    m = translate(m, vec3(-700.0, -550.0, 3000.0))
    m = rotate(m, radians(120.0), Z)
    m = scale(m, vec3(0.3, 5.0, 0.65))
    models[ESC_BASE].append(m)
    # For the second:
    m = IDENTITY
    m = translate(m, vec3(-700.0, -550.0, 4000.0))
    m = rotate(m, radians(120.0), Z)
    m = scale(m, vec3(0.3, 5.0, 0.65))
    models[ESC_BASE].append(m)
    scene.cube_buffers(ESC_BASE)

    # ESC_ARM:
    cubes[ESC_ARM] = cubesphere(500.0, 1, True)
    m = IDENTITY
    m = translate(m, vec3(-500.0, -300.0, 2800.0))
    m = rotate(m, radians(120.0), Z)
    m = scale(m, vec3(0.5, 4.1, 0.07))
    models[ESC_ARM].append(m)
    m = IDENTITY
    m = translate(m, vec3(-500.0, -300.0, 3200.0))
    m = rotate(m, radians(120.0), Z)
    m = scale(m, vec3(0.5, 4.1, 0.07))
    models[ESC_ARM].append(m)

    # for the second:
    m = IDENTITY
    m = translate(m, vec3(-500.0, -300.0, 3800.0))
    m = rotate(m, radians(120.0), Z)
    m = scale(m, vec3(0.5, 4.1, 0.07))
    models[ESC_ARM].append(m)
    m = IDENTITY
    m = translate(m, vec3(-500.0, -300.0, 4200.0))
    m = rotate(m, radians(120.0), Z)
    m = scale(m, vec3(0.5, 4.1, 0.07))
    models[ESC_ARM].append(m)
    scene.cube_buffers(ESC_ARM)
