"""Scene area: exterior (converted from Scene.cpp by tools/port_scene.py)."""

from __future__ import annotations

from pyglm.glm import radians, rotate, scale, translate, vec3

from ..geometry import cubesphere, cylinder, torus
from .builder import SceneBuilder
from .common import IDENTITY, X, Y, Z
from .names import (
    CYL_ADDITIONAL,
    CYL_BUILDING,
    ENTRY,
    ENTRY_BLOOR,
    GLASS_ROOF,
    MALL_DOOR,
    ROOF_BUILDING,
    SIDE_WALK,
    SPECIAL_BUILDING,
    SPECIAL_VIEW,
)


def build(scene: SceneBuilder) -> None:
    cubes, cylinders, toruses, models = scene.cubes, scene.cylinders, scene.toruses, scene.models
    # SPECIAL_BUILDING:
    # ..Left:
    cubes[SPECIAL_BUILDING] = cubesphere(1000.0, 1, False)
    m = IDENTITY
    m = translate(m, vec3(4000.0, 1050.0, 4100.0))
    m = rotate(m, radians(180.0), Y)
    m = scale(m, vec3(2.0, 3.57, 2 * 3.5))
    cur = m
    models[SPECIAL_BUILDING].append(m)
    # ..right:
    m = IDENTITY
    m = translate(m, vec3(-9450.0, 1050.0, -2940.0))
    m = rotate(m, radians(270.0), Y)
    m = scale(m, vec3(1.5 * 1.0, 3.57, 1.2 * 2 * 2.0))
    models[SPECIAL_BUILDING].append(m)
    # ..center:
    m = translate(m, vec3(0.0, 0.0, -2050.0))
    models[SPECIAL_BUILDING].append(m)
    # ..back-left:
    m = translate(m, vec3(8270.0, 50.0, 1000.0))
    m = rotate(m, radians(180.0), Y)
    m = scale(m, vec3(2.0, 1.16, 3.1))
    models[SPECIAL_BUILDING].append(m)
    # ..back-right:
    m = translate(cur, vec3(8690.0, -65.0, 200.0))
    m = rotate(m, radians(180.0), Y)
    m = scale(m, vec3(1.0, 1.12, 1.50))
    models[SPECIAL_BUILDING].append(m)

    scene.cube_buffers(SPECIAL_BUILDING)

    # SPECIAL_VIEW:
    # ..Left:
    cylinders[SPECIAL_VIEW] = cylinder(2200 * 1.0, 2200 * 1.0, 1000 * 1.0, 3, 10, False, 3)
    m = IDENTITY
    m = translate(m, vec3(5305.0, 1375.0, 4110.0))
    m = rotate(m, radians(95.0), Z)
    m = scale(m, vec3(0.82, 0.1, 2 * 4.05))
    models[SPECIAL_VIEW].append(m)
    # ..center:
    m = IDENTITY
    m = translate(m, vec3(400.0, 1370.0, -3945.0))
    m = rotate(m, radians(-90.0), Y)
    m = rotate(m, radians(86.0), Z)
    m = scale(m, vec3(0.82, 0.1, 1.2 * 2 * 2.31))
    models[SPECIAL_VIEW].append(m)
    # ..right:
    m = translate(m, vec3(0.0, 0.0, 1770.0))
    models[SPECIAL_VIEW].append(m)

    scene.cylinder_buffers(SPECIAL_VIEW)

    # ROOF BUILDING:
    toruses[ROOF_BUILDING] = torus(1.0, 0.3, 4, 5, True, 2)
    m = IDENTITY
    m = translate(m, vec3(-4500.0, 3600.0, 3250.0))
    m = scale(m, vec3(2.2 * 4250.0, 2500.0, 1.65 * 3800.0))
    m = rotate(m, radians(45.0), Y)
    models[ROOF_BUILDING].append(m)
    scene.torus_buffers(ROOF_BUILDING)

    # CYL_BUILDING:
    cylinders[CYL_BUILDING] = cylinder(1250 * 1.0, 1250 * 1.0, 1700 * 2.0, 12, 1, False, 2)
    m = IDENTITY
    m = translate(m, vec3(4020.0, 1100.0, -1150.0))
    m = rotate(m, radians(-220.0), Y)
    models[CYL_BUILDING].append(m)
    scene.cylinder_buffers(CYL_BUILDING)

    # CYL_ADDITIONAL:
    cylinders[CYL_ADDITIONAL] = cylinder(1250 * 1.0, 1250 * 1.0, 150 * 2.0, 36, 1, True, 2)
    m = IDENTITY
    m = translate(m, vec3(4020.0, 2965.0, -1150.0))
    m = rotate(m, radians(-200.0), Y)
    models[CYL_ADDITIONAL].append(m)

    m = translate(m, vec3(0.0, -3720.0, 0.0))
    m = scale(m, vec3(1.0, 1.2, 1.0))
    models[CYL_ADDITIONAL].append(m)

    scene.cylinder_buffers(CYL_ADDITIONAL)

    # GLASS_ROOF:
    cubes[GLASS_ROOF] = cubesphere(1000.0, 1, False)
    m = IDENTITY
    m = translate(m, vec3(-4530.0, 3450.0, 3200.0))
    m = scale(m, vec3(8.1, 0.1, 5.45))
    models[GLASS_ROOF].append(m)
    scene.cube_buffers(GLASS_ROOF)

    # ENTRY:
    toruses[ENTRY] = torus(1200 * 1.6, 1200 * 0.5, 4, 7, False, 3)
    m = IDENTITY
    m = translate(m, vec3(-4550.0, 100.0, -2220.0))
    m = rotate(m, radians(10.0), X)
    m = scale(m, vec3(1.252, 2.3, 1.0))
    m = rotate(m, radians(45.0), Z)
    models[ENTRY].append(m)
    scene.torus_buffers(ENTRY)

    # ENTRY_BLOOR:
    cubes[ENTRY_BLOOR] = cubesphere(1000.0, 1, False)
    m = IDENTITY
    m = translate(m, vec3(-4550.0, 1350.0, -2520.0))
    m = rotate(m, radians(10.0), X)
    m = scale(m, vec3(2.6, 2.2, 0.04))
    models[ENTRY_BLOOR].append(m)

    m = IDENTITY
    m = translate(m, vec3(-3600.0, -380.0, -2830.0))
    m = scale(m, vec3(0.7, 0.85, 0.04))
    models[ENTRY_BLOOR].append(m)
    m = translate(m, vec3(-2600.0, 0.0, 0.0))
    models[ENTRY_BLOOR].append(m)

    scene.cube_buffers(ENTRY_BLOOR)

    # MALL_DOOR
    cubes[MALL_DOOR] = cubesphere(1000.0, 1, False)
    m = IDENTITY
    m = translate(m, vec3(-4220.0, -380.0, -2770.0))
    m = scale(m, vec3(0.5, 0.85, 0.04))
    models[MALL_DOOR].append(m)
    m = translate(m, vec3(-1170.0, 0.0, 0.0))
    models[MALL_DOOR].append(m)
    scene.resize_instances(MALL_DOOR, 2)
    scene.cube_buffers(MALL_DOOR)

    # SIDE_WALK:
    cubes[SIDE_WALK] = cubesphere(1000.0, 1, False)
    m = IDENTITY
    m = translate(m, vec3(-4200.0, -1070.0, -5020.0))
    cur = m
    m = scale(m, vec3(23.15, 0.15, 3.8))
    models[SIDE_WALK].append(m)
    m = translate(m, vec3(0.0, -0.0, 4120.0))
    models[SIDE_WALK].append(m)
    m = translate(m, vec3(430.0, 0.0, -2056.0))
    m = scale(m, vec3(0.25, 1.0, 2.57))
    models[SIDE_WALK].append(m)
    m = translate(m, vec3(-3450.0, 0.0, 0.0))
    models[SIDE_WALK].append(m)

    scene.cube_buffers(SIDE_WALK)

    # *********************************************************************************************** */
