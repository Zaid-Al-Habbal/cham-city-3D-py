"""Scene area: outside (converted from Scene.cpp by tools/port_scene.py)."""

from __future__ import annotations

from pyglm.glm import radians, rotate, scale, translate, vec3

from ..geometry import cubesphere
from .builder import SceneBuilder
from .common import IDENTITY, X, Y
from .names import (
    BUILDING,
    MALL_LIGHT,
    OUTSIDE_GROUND,
    PAVING,
    ROAD,
    SMALL_TREE,
    STREET_LIGHT,
)


def build(scene: SceneBuilder) -> None:
    cubes, models = scene.cubes, scene.models
    # ROAD:
    cubes[ROAD] = cubesphere(2000.0, 1, False)
    m = IDENTITY
    m = translate(m, vec3(-7000.0, -1200.0, -11000.0))
    m = rotate(m, radians(90.0), Y)
    m = scale(m, vec3(3.5, 0.01, 14.0))
    models[ROAD].append(m)
    m = IDENTITY
    m = translate(m, vec3(13250.0, -1200.0, 3000.0))
    m = scale(m, vec3(3.5, 0.01, 20.0))
    models[ROAD].append(m)
    scene.cube_buffers(ROAD)

    # OUTSIDE_GROUND:
    cubes[OUTSIDE_GROUND] = cubesphere(2000.0, 1, False)
    m = IDENTITY
    m = translate(m, vec3(0.0, -1250.0, 0.0))
    m = scale(m, vec3(50.0, 0.01, 50.0))
    models[OUTSIDE_GROUND].append(m)
    scene.cube_buffers(OUTSIDE_GROUND)

    # PAVING:
    cubes[PAVING] = cubesphere(2000.0, 1, False)
    m = IDENTITY
    m = translate(m, vec3(-7000.0, -1150.0, -11000.0))
    m = rotate(m, radians(90.0), Y)
    m = scale(m, vec3(0.15, 0.05, 0.5))
    models[PAVING].append(m)
    for i in range(1, 9):
        m = IDENTITY
        m = translate(m, vec3(-7000.0 - (i * 1150.0), -1150.0, -11000.0))
        m = rotate(m, radians(90.0), Y)
        m = scale(m, vec3(0.15, 0.05, 0.5))
        models[PAVING].append(m)
    for i in range(1, 7):
        m = IDENTITY
        m = translate(m, vec3(-6000.0 + (i * 1150.0), -1150.0, -11000.0))
        m = rotate(m, radians(90.0), Y)
        m = scale(m, vec3(0.15, 0.05, 0.5))
        models[PAVING].append(m)
    for i in range(7, 12):
        m = IDENTITY
        m = translate(m, vec3(-5000.0 + (i * 1150.0), -1150.0, -11000.0))
        m = rotate(m, radians(90.0), Y)
        m = scale(m, vec3(0.15, 0.05, 0.5))
        models[PAVING].append(m)

    # RIGHT:
    m = IDENTITY
    m = translate(m, vec3(-7000.0, -1150.0, -15800.0))
    m = rotate(m, radians(90.0), Y)
    m = scale(m, vec3(0.7, 0.05, 0.5))
    models[PAVING].append(m)
    for i in range(1, 9):
        m = IDENTITY
        m = translate(m, vec3(-7000.0 - (i * 1150.0), -1150.0, -15800.0))
        m = rotate(m, radians(90.0), Y)
        m = scale(m, vec3(0.7, 0.05, 0.5))
        models[PAVING].append(m)
    for i in range(1, 14):
        m = IDENTITY
        m = translate(m, vec3(-7000.0 + (i * 1150.0), -1150.0, -15800.0))
        m = rotate(m, radians(90.0), Y)
        m = scale(m, vec3(0.7, 0.05, 0.5))
        models[PAVING].append(m)
    scene.cube_buffers(PAVING)

    # STREET_LIGHT:
    scene.load_model(STREET_LIGHT, "street_light")
    m = IDENTITY
    m = translate(m, vec3(-6000.0, -970.0, -7000.0))
    m = scale(m, vec3(3.0, 3.0, 3.0))
    models[STREET_LIGHT].append(m)
    m = IDENTITY
    m = translate(m, vec3(-2400.0, -970.0, -7000.0))
    m = scale(m, vec3(3.0, 3.0, 3.0))
    models[STREET_LIGHT].append(m)
    scene.model_buffers(STREET_LIGHT)

    # MALL_LIGHT:

    scene.load_model(MALL_LIGHT, "mall_light")
    m = IDENTITY
    m = translate(m, vec3(-1000.0, 3270.0, 1000.0))
    m = rotate(m, radians(-90.0), X)
    m = scale(m, vec3(600.0, 600.0, 300.0))
    models[MALL_LIGHT].append(m)
    m = IDENTITY
    m = translate(m, vec3(-1000.0, 3270.0, 5500.0))
    m = rotate(m, radians(-90.0), X)
    m = scale(m, vec3(600.0, 600.0, 300.0))
    models[MALL_LIGHT].append(m)
    m = IDENTITY
    m = translate(m, vec3(-8500.0, 3270.0, 1000.0))
    m = rotate(m, radians(-90.0), X)
    m = scale(m, vec3(600.0, 600.0, 300.0))
    models[MALL_LIGHT].append(m)
    m = IDENTITY
    m = translate(m, vec3(-8500.0, 3270.0, 5500.0))
    m = rotate(m, radians(-90.0), X)
    m = scale(m, vec3(600.0, 1000.0, 300.0))
    models[MALL_LIGHT].append(m)
    scene.model_buffers(MALL_LIGHT)

    # BUILDINGs:
    # RIGHT:
    cubes[BUILDING] = cubesphere(4000.0, 1, False)
    m = IDENTITY
    m = translate(m, vec3(-7000.0, 1100.0, -19000.0))
    m = scale(m, vec3(0.7, 1.0, 1.0))
    models[BUILDING].append(m)
    cur = m
    m = translate(m, vec3(7000.0, 0.0, 0.0))
    models[BUILDING].append(m)
    m = translate(m, vec3(7000.0, 0.0, 0.0))
    models[BUILDING].append(m)

    m = translate(cur, vec3(-7000.0, 0.0, 0.0))
    models[BUILDING].append(m)
    m = translate(cur, vec3(-7000.0, 0.0, 0.0))
    models[BUILDING].append(m)

    # LEFT:
    m = IDENTITY
    m = translate(m, vec3(18000.0, 1100.0, -1000.0))
    m = rotate(m, radians(-90.0), Y)
    m = scale(m, vec3(0.7, 1.0, 1.0))
    models[BUILDING].append(m)
    m = IDENTITY
    m = translate(m, vec3(18000.0, 1100.0, 6000.0))
    m = rotate(m, radians(-90.0), Y)
    m = scale(m, vec3(0.7, 1.0, 1.0))
    models[BUILDING].append(m)
    m = IDENTITY
    m = translate(m, vec3(18000.0, 1100.0, 13000.0))
    m = rotate(m, radians(-90.0), Y)
    m = scale(m, vec3(0.7, 1.0, 1.0))
    models[BUILDING].append(m)

    scene.cube_buffers(BUILDING)

    # SMALL_TREEs:
    scene.load_model(SMALL_TREE, "small_tree")
    m = IDENTITY
    m = translate(m, vec3(7000.0, -1100.0, -11000.0))
    m = scale(m, vec3(500.0, 500.0, 500.0))
    models[SMALL_TREE].append(m)
    for i in range(1, 7):
        m = IDENTITY
        m = translate(m, vec3(7000.0 - (i * 3500.0), -1100.0, -11000.0))
        m = scale(m, vec3(500.0, 500.0, 500.0))
        models[SMALL_TREE].append(m)

    scene.model_buffers(SMALL_TREE)
