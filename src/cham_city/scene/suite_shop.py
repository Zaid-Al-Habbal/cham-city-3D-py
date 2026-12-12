"""Scene area: suite shop (converted from Scene.cpp by tools/port_scene.py)."""

from __future__ import annotations

from pyglm.glm import radians, rotate, scale, translate, vec3

from ..geometry import cubesphere, cylinder
from .builder import SceneBuilder
from .common import IDENTITY, Y, Z
from .names import (
    CASHIER,
    CIRCLE_LIGHT,
    CLOTHS_PLACE,
    MIRROR,
    SCREEN,
    SHOP_BLOOR,
    SUITE1_OBJ,
    SUITE2_OBJ,
    SUITE_GROUND,
    SUITE_SHOP,
)


def build(scene: SceneBuilder) -> None:
    cubes, cylinders, models = scene.cubes, scene.cylinders, scene.models
    # SUITE_SHOP:
    # ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

    # Ground Floor:+++++++++++++++++++++++++++++++++++++++++++++++++
    cubes[SUITE_SHOP] = cubesphere(500.0, 1, False)
    m = IDENTITY
    m = translate(m, vec3(320.0, -300.0, -2850.0))
    m = rotate(m, radians(-90.0), Y)
    m = scale(m, vec3(3.0, 2.1, 9.2))
    models[SUITE_SHOP].append(m)
    scene.cube_buffers(SUITE_SHOP)

    # SUITE_GROUND
    cubes[SUITE_GROUND] = cubesphere(500.0, 1, False)
    m = IDENTITY
    m = translate(m, vec3(320.0, -900.0, -2850.0))  # oldZ = -2850 , I added 13150
    m = rotate(m, radians(-90.0), Y)
    m = scale(m, vec3(3.0, 0.005, 9.2))
    models[SUITE_GROUND].append(m)
    cubes[SUITE_GROUND] = cubes[SUITE_GROUND].reversed()
    scene.cube_buffers(SUITE_GROUND)

    # CIRCLE_LIGHT:
    cylinders[CIRCLE_LIGHT] = cylinder(60.0, 60.0, 10.0, 36, 1, True, 2)
    m = IDENTITY
    m = translate(m, vec3(0.0, 280.0, -2900.0))
    models[CIRCLE_LIGHT].append(m)
    m = translate(m, vec3(-1500.0, 0.0, 0.0))
    models[CIRCLE_LIGHT].append(m)
    m = translate(m, vec3(3000.0, 0.0, 0.0))
    models[CIRCLE_LIGHT].append(m)
    scene.cylinder_buffers(CIRCLE_LIGHT)

    # CLOTHS_PLACE:
    cylinders[CLOTHS_PLACE] = cylinder(10.0, 10.0, 3600.0, 36, 1, True, 1)
    m = IDENTITY
    m = translate(m, vec3(400.0, -500.0, -3555.0))
    models[CLOTHS_PLACE].append(m)
    m = translate(m, vec3(0.0, 0.0, 800.0))
    models[CLOTHS_PLACE].append(m)
    scene.cylinder_buffers(CLOTHS_PLACE)

    # First Line:
    # SUITE1_OBJ:
    m = IDENTITY
    m = translate(m, vec3(-1350.0, -710.0, -3550.0))
    m = rotate(m, radians(90.0), Y)
    m = scale(m, vec3(500.0, 500.0, 500.0))
    models[SUITE1_OBJ].append(m)
    for _ in range(0, 70):
        m = translate(m, vec3(0.0, 0.0, 0.05))
        models[SUITE1_OBJ].append(m)

    # SUITE2_OBJ:
    for _ in range(0, 70):
        m = translate(m, vec3(0.0, 0.0, 0.05))
        models[SUITE2_OBJ].append(m)

    # Second Line:
    # SUITE2_OBJ:
    m = IDENTITY
    m = translate(m, vec3(-1350.0, -710.0, -2750.0))
    m = rotate(m, radians(90.0), Y)
    m = scale(m, vec3(500.0, 500.0, 500.0))
    models[SUITE2_OBJ].append(m)

    for _ in range(0, 70):
        m = translate(m, vec3(0.0, 0.0, 0.05))
        models[SUITE2_OBJ].append(m)

    # SUITE1_OBJ:
    for _ in range(0, 70):
        m = translate(m, vec3(0.0, 0.0, 0.05))
        models[SUITE1_OBJ].append(m)
    scene.square_buffers(SUITE1_OBJ)
    scene.square_buffers(SUITE2_OBJ)

    # CASHIER:
    cubes[CASHIER] = cubesphere(200.0, 1, True)
    m = IDENTITY
    m = translate(m, vec3(-2050.0, -710.0, -3050.0))
    m = rotate(m, radians(180.0), Y)
    m = scale(m, vec3(1.0, 1.4, 4.0))
    models[CASHIER].append(m)
    scene.cube_buffers(CASHIER)

    # SCREEN:
    cubes[SCREEN] = cubesphere(50.0, 1, True)
    m = IDENTITY
    m = translate(m, vec3(-2050.0, -460.0, -3050.0))
    m = rotate(m, radians(189.0), Y)
    m = scale(m, vec3(0.1, 1.6, 2.8))
    models[SCREEN].append(m)
    m = translate(m, vec3(0.0, -35.0, 0.0))
    m = scale(m, vec3(2.0, 0.6, 0.2))
    models[SCREEN].append(m)
    scene.cube_buffers(SCREEN)

    # MIRROR:
    cubes[MIRROR] = cubesphere(100.0, 1, False)
    m = IDENTITY
    m = translate(m, vec3(2940.0, -350.0, -3050.0))
    m = rotate(m, radians(180.0), Z)
    m = scale(m, vec3(0.1, 8.0, 4.0))
    models[MIRROR].append(m)
    scene.cube_buffers(MIRROR)

    # SHOP_BLOOR
    cubes[SHOP_BLOOR] = cubesphere(100.0, 1, False)
    m = IDENTITY
    m = translate(m, vec3(550.0, -280.0, -2000.0))
    m = scale(m, vec3(41.0, 9.8, 0.05))
    models[SHOP_BLOOR].append(m)
    m = IDENTITY
    m = translate(m, vec3(-2080.0, 50.0, -2000.0))
    m = scale(m, vec3(4.4, 4.0, 0.05))
    models[SHOP_BLOOR].append(m)
    scene.cube_buffers(SHOP_BLOOR)

    # Second Floor:+++++++++++++++++++++++++++++++++++++++++++++++++
    cubes[SUITE_SHOP] = cubesphere(500.0, 1, False)
    m = IDENTITY
    m = translate(m, vec3(320.0, -300.0 + 1300.0, -2850.0))
    m = rotate(m, radians(-90.0), Y)
    m = scale(m, vec3(3.0, 2.1, 9.2))
    models[SUITE_SHOP].append(m)
    scene.cube_buffers(SUITE_SHOP)

    # SUITE_GROUND
    m = IDENTITY
    m = translate(m, vec3(320.0, -900.0 + 1300.0, -2850.0))  # oldZ = -2850 , I added 13150
    m = rotate(m, radians(-90.0), Y)
    m = scale(m, vec3(3.0, 0.005, 9.2))
    models[SUITE_GROUND].append(m)
    scene.cube_buffers(SUITE_GROUND)

    # CIRCLE_LIGHT:
    cylinders[CIRCLE_LIGHT] = cylinder(60.0, 60.0, 10.0, 36, 1, True, 2)
    m = IDENTITY
    m = translate(m, vec3(0.0, 280.0 + 1300.0, -2900.0))
    models[CIRCLE_LIGHT].append(m)
    m = translate(m, vec3(-1500.0, 0.0, 0.0))
    models[CIRCLE_LIGHT].append(m)
    m = translate(m, vec3(3000.0, 0.0, 0.0))
    models[CIRCLE_LIGHT].append(m)
    scene.cylinder_buffers(CIRCLE_LIGHT)

    # CLOTHS_PLACE:
    cylinders[CLOTHS_PLACE] = cylinder(10.0, 10.0, 3600.0, 36, 1, True, 1)
    m = IDENTITY
    m = translate(m, vec3(400.0, -500.0 + 1300.0, -3555.0))
    models[CLOTHS_PLACE].append(m)
    m = translate(m, vec3(0.0, 0.0, 800.0))
    models[CLOTHS_PLACE].append(m)
    scene.cylinder_buffers(CLOTHS_PLACE)

    # First Line:
    # SUITE1_OBJ:
    m = IDENTITY
    m = translate(m, vec3(-1350.0, -710.0 + 1300.0, -3550.0))
    m = rotate(m, radians(90.0), Y)
    m = scale(m, vec3(500.0, 500.0, 500.0))
    models[SUITE1_OBJ].append(m)
    for _ in range(0, 70):
        m = translate(m, vec3(0.0, 0.0, 0.05))
        models[SUITE1_OBJ].append(m)

    # SUITE2_OBJ:
    for _ in range(0, 70):
        m = translate(m, vec3(0.0, 0.0, 0.05))
        models[SUITE2_OBJ].append(m)

    # Second Line:
    # SUITE2_OBJ:
    m = IDENTITY
    m = translate(m, vec3(-1350.0, -710.0 + 1300.0, -2750.0))
    m = rotate(m, radians(90.0), Y)
    m = scale(m, vec3(500.0, 500.0, 500.0))
    models[SUITE2_OBJ].append(m)

    for _ in range(0, 70):
        m = translate(m, vec3(0.0, 0.0, 0.05))
        models[SUITE2_OBJ].append(m)

    # SUITE1_OBJ:
    for _ in range(0, 70):
        m = translate(m, vec3(0.0, 0.0, 0.05))
        models[SUITE1_OBJ].append(m)
    scene.square_buffers(SUITE1_OBJ)
    scene.square_buffers(SUITE2_OBJ)

    # CASHIER:
    cubes[CASHIER] = cubesphere(200.0, 1, True)
    m = IDENTITY
    m = translate(m, vec3(-2050.0, -710.0 + 1300.0, -3050.0))
    m = rotate(m, radians(180.0), Y)
    m = scale(m, vec3(1.0, 1.4, 4.0))
    models[CASHIER].append(m)
    scene.cube_buffers(CASHIER)

    # SCREEN:
    cubes[SCREEN] = cubesphere(50.0, 1, True)
    m = IDENTITY
    m = translate(m, vec3(-2050.0, -460.0 + 1300.0, -3050.0))
    m = rotate(m, radians(189.0), Y)
    m = scale(m, vec3(0.1, 1.6, 2.8))
    models[SCREEN].append(m)
    m = translate(m, vec3(0.0, -35.0, 0.0))
    m = scale(m, vec3(2.0, 0.6, 0.2))
    models[SCREEN].append(m)
    scene.cube_buffers(SCREEN)

    # MIRROR:
    cubes[MIRROR] = cubesphere(100.0, 1, False)
    m = IDENTITY
    m = translate(m, vec3(2940.0, -350.0 + 1300.0, -3050.0))
    m = rotate(m, radians(180.0), Z)
    m = scale(m, vec3(0.1, 8.0, 4.0))
    models[MIRROR].append(m)
    scene.cube_buffers(MIRROR)

    # SHOP_BLOOR
    m = IDENTITY
    m = translate(m, vec3(550.0, -280.0 + 1300.0, -2000.0))
    m = scale(m, vec3(41.0, 9.8, 0.05))
    models[SHOP_BLOOR].append(m)
    m = IDENTITY
    m = translate(m, vec3(-2080.0, 50.0 + 1300.0, -2000.0))
    m = scale(m, vec3(4.4, 4.0, 0.05))
    models[SHOP_BLOOR].append(m)
    scene.cube_buffers(SHOP_BLOOR)

    # First Floor:+++++++++++++++++++++++++++++++++++++++++++++++++
    cubes[SUITE_SHOP] = cubesphere(500.0, 1, False)
    m = IDENTITY
    m = translate(m, vec3(320.0, -300.0 + 2600.0, -2850.0))
    m = rotate(m, radians(-90.0), Y)
    m = scale(m, vec3(3.0, 2.1, 9.2))
    models[SUITE_SHOP].append(m)
    scene.cube_buffers(SUITE_SHOP)

    # SUITE_GROUND
    m = IDENTITY
    m = translate(m, vec3(320.0, -900.0 + 2600.0, -2850.0))  # oldZ = -2850 , I added 13150
    m = rotate(m, radians(-90.0), Y)
    m = scale(m, vec3(3.0, 0.005, 9.2))
    models[SUITE_GROUND].append(m)
    scene.cube_buffers(SUITE_GROUND)

    # CIRCLE_LIGHT:
    cylinders[CIRCLE_LIGHT] = cylinder(60.0, 60.0, 10.0, 36, 1, True, 2)
    m = IDENTITY
    m = translate(m, vec3(0.0, 280.0 + 2600.0, -2900.0))
    models[CIRCLE_LIGHT].append(m)
    m = translate(m, vec3(-1500.0, 0.0, 0.0))
    models[CIRCLE_LIGHT].append(m)
    m = translate(m, vec3(3000.0, 0.0, 0.0))
    models[CIRCLE_LIGHT].append(m)
    scene.cylinder_buffers(CIRCLE_LIGHT)

    # CLOTHS_PLACE:
    cylinders[CLOTHS_PLACE] = cylinder(10.0, 10.0, 3600.0, 36, 1, True, 1)
    m = IDENTITY
    m = translate(m, vec3(400.0, -500.0 + 2600.0, -3555.0))
    models[CLOTHS_PLACE].append(m)
    m = translate(m, vec3(0.0, 0.0, 800.0))
    models[CLOTHS_PLACE].append(m)
    scene.cylinder_buffers(CLOTHS_PLACE)

    # First Line:
    # SUITE1_OBJ:
    m = IDENTITY
    m = translate(m, vec3(-1350.0, -710.0 + 2600.0, -3550.0))
    m = rotate(m, radians(90.0), Y)
    m = scale(m, vec3(500.0, 500.0, 500.0))
    models[SUITE1_OBJ].append(m)
    for _ in range(0, 70):
        m = translate(m, vec3(0.0, 0.0, 0.05))
        models[SUITE1_OBJ].append(m)

    # SUITE2_OBJ:
    for _ in range(0, 70):
        m = translate(m, vec3(0.0, 0.0, 0.05))
        models[SUITE2_OBJ].append(m)

    # Second Line:
    # SUITE2_OBJ:
    m = IDENTITY
    m = translate(m, vec3(-1350.0, -710.0 + 2600.0, -2750.0))
    m = rotate(m, radians(90.0), Y)
    m = scale(m, vec3(500.0, 500.0, 500.0))
    models[SUITE2_OBJ].append(m)

    for _ in range(0, 70):
        m = translate(m, vec3(0.0, 0.0, 0.05))
        models[SUITE2_OBJ].append(m)

    # SUITE1_OBJ:
    for _ in range(0, 70):
        m = translate(m, vec3(0.0, 0.0, 0.05))
        models[SUITE1_OBJ].append(m)
    scene.square_buffers(SUITE1_OBJ)
    scene.square_buffers(SUITE2_OBJ)

    # CASHIER:
    cubes[CASHIER] = cubesphere(200.0, 1, True)
    m = IDENTITY
    m = translate(m, vec3(-2050.0, -710.0 + 2600.0, -3050.0))
    m = rotate(m, radians(180.0), Y)
    m = scale(m, vec3(1.0, 1.4, 4.0))
    models[CASHIER].append(m)
    scene.cube_buffers(CASHIER)

    # SCREEN:
    cubes[SCREEN] = cubesphere(50.0, 1, True)
    m = IDENTITY
    m = translate(m, vec3(-2050.0, -460.0 + 2600.0, -3050.0))
    m = rotate(m, radians(189.0), Y)
    m = scale(m, vec3(0.1, 1.6, 2.8))
    models[SCREEN].append(m)
    m = translate(m, vec3(0.0, -35.0, 0.0))
    m = scale(m, vec3(2.0, 0.6, 0.2))
    models[SCREEN].append(m)
    scene.cube_buffers(SCREEN)

    # MIRROR:
    cubes[MIRROR] = cubesphere(100.0, 1, False)
    m = IDENTITY
    m = translate(m, vec3(2940.0, -350.0 + 2600.0, -3050.0))
    m = rotate(m, radians(180.0), Z)
    m = scale(m, vec3(0.1, 8.0, 4.0))
    models[MIRROR].append(m)
    scene.cube_buffers(MIRROR)

    # SHOP_BLOOR
    m = IDENTITY
    m = translate(m, vec3(550.0, -280.0 + 2600.0, -2000.0))
    m = scale(m, vec3(41.0, 9.8, 0.05))
    models[SHOP_BLOOR].append(m)
    m = IDENTITY
    m = translate(m, vec3(-2080.0, 50.0 + 2600.0, -2000.0))
    m = scale(m, vec3(4.4, 4.0, 0.05))
    models[SHOP_BLOOR].append(m)
    scene.cube_buffers(SHOP_BLOOR)

    # ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
