"""Scene area: billboards (converted from Scene.cpp by tools/port_scene.py)."""

from __future__ import annotations

from pyglm.glm import radians, rotate, scale, translate, vec3

from ..geometry import cubesphere
from .builder import SceneBuilder
from .common import IDENTITY, X, Z
from .names import (
    AD1,
    AD2,
    AD3,
    AD4,
    AD5,
    AD6,
    AD7,
)


def build(scene: SceneBuilder) -> None:
    cubes, models = scene.cubes, scene.models
    # AD1:
    cubes[AD1] = cubesphere(2000.0, 1, False)
    m = IDENTITY
    m = translate(m, vec3(1700.0, 1200.0, -4100.0))
    m = rotate(m, radians(-170.0), X)
    m = rotate(m, radians(180.0), Z)
    m = scale(m, vec3(1.0, 0.6, 0.03))
    models[AD1].append(m)
    scene.cube_buffers(AD1)

    # AD2:
    cubes[AD2] = cubesphere(2000.0, 1, False)
    m = IDENTITY
    m = translate(m, vec3(1700.0 - 2700.0, 1200.0, -4100.0))
    m = rotate(m, radians(-170.0), X)
    m = rotate(m, radians(180.0), Z)
    m = scale(m, vec3(1.0, 0.6, 0.03))
    models[AD2].append(m)
    scene.cube_buffers(AD2)

    # AD3:
    cubes[AD3] = cubesphere(2000.0, 1, False)
    m = IDENTITY
    m = translate(m, vec3(-8000.0, 1200.0, -4100.0))
    m = rotate(m, radians(-170.0), X)
    m = rotate(m, radians(180.0), Z)
    m = scale(m, vec3(1.0, 0.6, 0.03))
    models[AD3].append(m)
    scene.cube_buffers(AD3)

    # AD4:
    cubes[AD4] = cubesphere(2000.0, 1, False)
    m = IDENTITY
    m = translate(m, vec3(-8000.0 - 2700.0, 1200.0, -4100.0))
    m = rotate(m, radians(-170.0), X)
    m = rotate(m, radians(180.0), Z)
    m = scale(m, vec3(1.0, 0.6, 0.03))
    models[AD4].append(m)
    scene.cube_buffers(AD4)

    # AD5:
    cubes[AD5] = cubesphere(2000.0, 1, False)
    m = IDENTITY
    m = translate(m, vec3(5500.0, 1200.0, 1500.0))
    m = rotate(m, radians(10.0), Z)
    m = scale(m, vec3(0.03, 0.6, 1.0))
    models[AD5].append(m)
    scene.cube_buffers(AD5)

    # AD6:
    cubes[AD6] = cubesphere(2000.0, 1, False)
    m = IDENTITY
    m = translate(m, vec3(5500.0, 1200.0, 1500.0 + 2700.0))
    m = rotate(m, radians(10.0), Z)
    m = scale(m, vec3(0.03, 0.6, 1.0))
    models[AD6].append(m)
    scene.cube_buffers(AD6)

    # AD7:
    cubes[AD7] = cubesphere(2000.0, 1, False)
    m = IDENTITY
    m = translate(m, vec3(5500.0, 1200.0, 1500.0 + 2700.0 + 2700.0))
    m = rotate(m, radians(10.0), Z)
    m = scale(m, vec3(0.03, 0.6, 1.0))
    models[AD7].append(m)
    scene.cube_buffers(AD7)
