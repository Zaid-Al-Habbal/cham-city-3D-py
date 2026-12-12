"""Scene area: shirt shop (converted from Scene.cpp by tools/port_scene.py)."""

from __future__ import annotations

from pyglm.glm import radians, rotate, scale, translate, vec3

from ..geometry import cubesphere, cylinder
from .builder import SceneBuilder
from .common import IDENTITY, Y, Z
from .names import (
    CASHIER2,
    CIRCLE_LIGHT_2,
    CLOTHS_PLACE_2,
    MIRROR2,
    SCREEN,
    SHIRT1_OBJ,
    SHIRT2_OBJ,
    SHIRT_GROUND,
    SHIRT_SHOP,
    SHOP_BLOOR,
)


def build(scene: SceneBuilder) -> None:
    cubes, cylinders, models = scene.cubes, scene.cylinders, scene.models
    # SHIRT_SHOP:::::::::::::::::::::::

    # Ground Floor:+++++++++++++++++++++++++++++++++++++++++++++++++
    cubes[SHIRT_SHOP] = cubesphere(500.0, 1, False)
    m = IDENTITY
    m = translate(m, vec3(320.0, -300.0, 10300.0))  # oldZ = -2850 , I added 13150
    m = rotate(m, radians(-270.0), Y)
    m = scale(m, vec3(3.0, 2.1, 9.2))
    models[SHIRT_SHOP].append(m)
    scene.cube_buffers(SHIRT_SHOP)

    # SHIRT_GROUND
    cubes[SHIRT_GROUND] = cubesphere(500.0, 1, False)
    m = IDENTITY
    m = translate(m, vec3(320.0, -900.0, 10300.0))  # oldZ = -2850 , I added 13150
    m = rotate(m, radians(-270.0), Y)
    m = scale(m, vec3(3.0, 0.005, 9.2))
    models[SHIRT_GROUND].append(m)
    cubes[SHIRT_GROUND] = cubes[SHIRT_GROUND].reversed()
    scene.cube_buffers(SHIRT_GROUND)

    # CIRCLE_LIGHT_2:
    cylinders[CIRCLE_LIGHT_2] = cylinder(60.0, 60.0, 10.0, 36, 1, True, 2)
    m = IDENTITY
    m = translate(m, vec3(0.0, 280.0, 10250.0))
    models[CIRCLE_LIGHT_2].append(m)
    m = translate(m, vec3(-1500.0, 0.0, 0.0))
    models[CIRCLE_LIGHT_2].append(m)
    m = translate(m, vec3(3000.0, 0.0, 0.0))
    models[CIRCLE_LIGHT_2].append(m)
    scene.cylinder_buffers(CIRCLE_LIGHT_2)

    # CLOTHS_PLACE_2:
    cylinders[CLOTHS_PLACE_2] = cylinder(10.0, 10.0, 3600.0, 36, 1, True, 1)
    m = IDENTITY
    m = translate(m, vec3(400.0, -500.0, -3555.0 + 13150.0))
    models[CLOTHS_PLACE_2].append(m)
    m = translate(m, vec3(0.0, 0.0, 800.0))
    models[CLOTHS_PLACE_2].append(m)
    scene.cylinder_buffers(CLOTHS_PLACE_2)

    # First Line:
    # SHIRT1_OBJ:
    m = IDENTITY
    m = translate(m, vec3(-1350.0, -710.0, -3550.0 + 13150.0))
    m = rotate(m, radians(90.0), Y)
    m = scale(m, vec3(500.0, 500.0, 500.0))
    models[SHIRT1_OBJ].append(m)
    for _ in range(0, 70):
        m = translate(m, vec3(0.0, 0.0, 0.05))
        models[SHIRT1_OBJ].append(m)

    # SHIRT2_OBJ:
    for _ in range(0, 70):
        m = translate(m, vec3(0.0, 0.0, 0.05))
        models[SHIRT2_OBJ].append(m)

    # Second Line:
    # SHIRT2_OBJ:
    m = IDENTITY
    m = translate(m, vec3(-1350.0, -710.0, -2750.0 + 13150.0))
    m = rotate(m, radians(90.0), Y)
    m = scale(m, vec3(500.0, 500.0, 500.0))
    models[SHIRT2_OBJ].append(m)

    for _ in range(0, 70):
        m = translate(m, vec3(0.0, 0.0, 0.05))
        models[SHIRT2_OBJ].append(m)

    # SHIRT1_OBJ:
    for _ in range(0, 70):
        m = translate(m, vec3(0.0, 0.0, 0.05))
        models[SHIRT1_OBJ].append(m)
    scene.square_buffers(SHIRT1_OBJ)
    scene.square_buffers(SHIRT2_OBJ)

    # CASHIER2:
    cubes[CASHIER2] = cubesphere(200.0, 1, True)
    m = IDENTITY
    m = translate(m, vec3(-2050.0, -710.0, -3050.0 + 13550.0))
    m = rotate(m, radians(180.0), Y)
    m = scale(m, vec3(1.0, 1.4, 4.0))
    models[CASHIER2].append(m)
    scene.cube_buffers(CASHIER2)

    # SCREEN:
    cubes[SCREEN] = cubesphere(50.0, 1, True)
    m = IDENTITY
    m = translate(m, vec3(-2050.0, -460.0, -3050.0 + 13550.0))
    m = rotate(m, radians(189.0), Y)
    m = scale(m, vec3(0.1, 1.6, 2.8))
    models[SCREEN].append(m)
    m = translate(m, vec3(0.0, -35.0, 0.0))
    m = scale(m, vec3(2.0, 0.6, 0.2))
    models[SCREEN].append(m)
    scene.cube_buffers(SCREEN)

    # MIRROR2:
    cubes[MIRROR2] = cubesphere(100.0, 1, False)
    m = IDENTITY
    m = translate(m, vec3(2940.0, -350.0, -3050.0 + 13150.0))
    m = rotate(m, radians(180.0), Z)
    m = scale(m, vec3(0.1, 8.0, 4.0))
    models[MIRROR2].append(m)
    scene.cube_buffers(MIRROR2)

    # SHOP_BLOOR
    m = IDENTITY
    m = translate(m, vec3(550.0, -280.0, -2000.0 + 11450.0))
    m = scale(m, vec3(41.0, 9.8, 0.05))
    models[SHOP_BLOOR].append(m)
    m = IDENTITY
    m = translate(m, vec3(-2080.0, 50.0, -2000.0 + 11450.0))
    m = scale(m, vec3(4.4, 4.0, 0.05))
    models[SHOP_BLOOR].append(m)
    scene.cube_buffers(SHOP_BLOOR)

    # First Floor:+++++++++++++++++++++++++++++++++++++++++++++++++

    cubes[SHIRT_SHOP] = cubesphere(500.0, 1, False)
    m = IDENTITY
    m = translate(m, vec3(320.0, -300.0 + 1300.0, 10300.0))  # oldZ = -2850 , I added 13150
    m = rotate(m, radians(-270.0), Y)
    m = scale(m, vec3(3.0, 2.1, 9.2))
    models[SHIRT_SHOP].append(m)
    scene.cube_buffers(SHIRT_SHOP)

    # SHIRT_GROUND
    m = IDENTITY
    m = translate(m, vec3(320.0, -900.0 + 1300.0, 10300.0))  # oldZ = -2850 , I added 13150
    m = rotate(m, radians(-270.0), Y)
    m = scale(m, vec3(3.0, 0.005, 9.2))
    models[SHIRT_GROUND].append(m)
    scene.cube_buffers(SHIRT_GROUND)

    # CIRCLE_LIGHT_2:
    cylinders[CIRCLE_LIGHT_2] = cylinder(60.0, 60.0, 10.0, 36, 1, True, 2)
    m = IDENTITY
    m = translate(m, vec3(0.0, 280.0 + 1300.0, 10250.0))
    models[CIRCLE_LIGHT_2].append(m)
    m = translate(m, vec3(-1500.0, 0.0, 0.0))
    models[CIRCLE_LIGHT_2].append(m)
    m = translate(m, vec3(3000.0, 0.0, 0.0))
    models[CIRCLE_LIGHT_2].append(m)
    scene.cylinder_buffers(CIRCLE_LIGHT_2)

    # CLOTHS_PLACE_2:
    cylinders[CLOTHS_PLACE_2] = cylinder(10.0, 10.0, 3600.0, 36, 1, True, 1)
    m = IDENTITY
    m = translate(m, vec3(400.0, -500.0 + 1300.0, -3555.0 + 13150.0))
    models[CLOTHS_PLACE_2].append(m)
    m = translate(m, vec3(0.0, 0.0, 800.0))
    models[CLOTHS_PLACE_2].append(m)
    scene.cylinder_buffers(CLOTHS_PLACE_2)

    # First Line:
    # SHIRT1_OBJ:
    m = IDENTITY
    m = translate(m, vec3(-1350.0, -710.0 + 1300.0, -3550.0 + 13150.0))
    m = rotate(m, radians(90.0), Y)
    m = scale(m, vec3(500.0, 500.0, 500.0))
    models[SHIRT1_OBJ].append(m)
    for _ in range(0, 70):
        m = translate(m, vec3(0.0, 0.0, 0.05))
        models[SHIRT1_OBJ].append(m)

    # SHIRT2_OBJ:
    for _ in range(0, 70):
        m = translate(m, vec3(0.0, 0.0, 0.05))
        models[SHIRT2_OBJ].append(m)

    # Second Line:
    # SHIRT2_OBJ:
    m = IDENTITY
    m = translate(m, vec3(-1350.0, -710.0 + 1300.0, -2750.0 + 13150.0))
    m = rotate(m, radians(90.0), Y)
    m = scale(m, vec3(500.0, 500.0, 500.0))
    models[SHIRT2_OBJ].append(m)

    for _ in range(0, 70):
        m = translate(m, vec3(0.0, 0.0, 0.05))
        models[SHIRT2_OBJ].append(m)

    # SHIRT1_OBJ:
    for _ in range(0, 70):
        m = translate(m, vec3(0.0, 0.0, 0.05))
        models[SHIRT1_OBJ].append(m)
    scene.square_buffers(SHIRT1_OBJ)
    scene.square_buffers(SHIRT2_OBJ)

    # CASHIER2:
    cubes[CASHIER2] = cubesphere(200.0, 1, True)
    m = IDENTITY
    m = translate(m, vec3(-2050.0, -710.0 + 1300.0, -3050.0 + 13550.0))
    m = rotate(m, radians(180.0), Y)
    m = scale(m, vec3(1.0, 1.4, 4.0))
    models[CASHIER2].append(m)
    scene.cube_buffers(CASHIER2)

    # SCREEN:
    cubes[SCREEN] = cubesphere(50.0, 1, True)
    m = IDENTITY
    m = translate(m, vec3(-2050.0, -460.0 + 1300.0, -3050.0 + 13550.0))
    m = rotate(m, radians(189.0), Y)
    m = scale(m, vec3(0.1, 1.6, 2.8))
    models[SCREEN].append(m)
    m = translate(m, vec3(0.0, -35.0, 0.0))
    m = scale(m, vec3(2.0, 0.6, 0.2))
    models[SCREEN].append(m)
    scene.cube_buffers(SCREEN)

    # MIRROR2:
    cubes[MIRROR2] = cubesphere(100.0, 1, False)
    m = IDENTITY
    m = translate(m, vec3(2940.0, -350.0 + 1300.0, -3050.0 + 13150.0))
    m = rotate(m, radians(180.0), Z)
    m = scale(m, vec3(0.1, 8.0, 4.0))
    models[MIRROR2].append(m)
    scene.cube_buffers(MIRROR2)

    # SHOP_BLOOR
    m = IDENTITY
    m = translate(m, vec3(550.0, -280.0 + 1300.0, -2000.0 + 11450.0))
    m = scale(m, vec3(41.0, 9.8, 0.05))
    models[SHOP_BLOOR].append(m)
    m = IDENTITY
    m = translate(m, vec3(-2080.0, 50.0 + 1300.0, -2000.0 + 11450.0))
    m = scale(m, vec3(4.4, 4.0, 0.05))
    models[SHOP_BLOOR].append(m)
    scene.cube_buffers(SHOP_BLOOR)

    # Second Floor:+++++++++++++++++++++++++++++++++++++++++++++++++

    cubes[SHIRT_SHOP] = cubesphere(500.0, 1, False)
    m = IDENTITY
    m = translate(m, vec3(320.0, -300.0 + 2600.0, 10300.0))  # oldZ = -2850 , I added 13150
    m = rotate(m, radians(-270.0), Y)
    m = scale(m, vec3(3.0, 2.1, 9.2))
    models[SHIRT_SHOP].append(m)
    scene.cube_buffers(SHIRT_SHOP)

    # SHIRT_GROUND
    m = IDENTITY
    m = translate(m, vec3(320.0, -900.0 + 2600.0, 10300.0))  # oldZ = -2850 , I added 13150
    m = rotate(m, radians(-270.0), Y)
    m = scale(m, vec3(3.0, 0.005, 9.2))
    models[SHIRT_GROUND].append(m)
    scene.cube_buffers(SHIRT_GROUND)

    # CIRCLE_LIGHT_2:
    cylinders[CIRCLE_LIGHT_2] = cylinder(60.0, 60.0, 10.0, 36, 1, True, 2)
    m = IDENTITY
    m = translate(m, vec3(0.0, 280.0 + 2600.0, 10250.0))
    models[CIRCLE_LIGHT_2].append(m)
    m = translate(m, vec3(-1500.0, 0.0, 0.0))
    models[CIRCLE_LIGHT_2].append(m)
    m = translate(m, vec3(3000.0, 0.0, 0.0))
    models[CIRCLE_LIGHT_2].append(m)
    scene.cylinder_buffers(CIRCLE_LIGHT_2)

    # CLOTHS_PLACE_2:
    cylinders[CLOTHS_PLACE_2] = cylinder(10.0, 10.0, 3600.0, 36, 1, True, 1)
    m = IDENTITY
    m = translate(m, vec3(400.0, -500.0 + 2600.0, -3555.0 + 13150.0))
    models[CLOTHS_PLACE_2].append(m)
    m = translate(m, vec3(0.0, 0.0, 800.0))
    models[CLOTHS_PLACE_2].append(m)
    scene.cylinder_buffers(CLOTHS_PLACE_2)

    # First Line:
    # SHIRT1_OBJ:
    m = IDENTITY
    m = translate(m, vec3(-1350.0, -710.0 + 2600.0, -3550.0 + 13150.0))
    m = rotate(m, radians(90.0), Y)
    m = scale(m, vec3(500.0, 500.0, 500.0))
    models[SHIRT1_OBJ].append(m)
    for _ in range(0, 70):
        m = translate(m, vec3(0.0, 0.0, 0.05))
        models[SHIRT1_OBJ].append(m)

    # SHIRT2_OBJ:
    for _ in range(0, 70):
        m = translate(m, vec3(0.0, 0.0, 0.05))
        models[SHIRT2_OBJ].append(m)

    # Second Line:
    # SHIRT2_OBJ:
    m = IDENTITY
    m = translate(m, vec3(-1350.0, -710.0 + 2600.0, -2750.0 + 13150.0))
    m = rotate(m, radians(90.0), Y)
    m = scale(m, vec3(500.0, 500.0, 500.0))
    models[SHIRT2_OBJ].append(m)

    for _ in range(0, 70):
        m = translate(m, vec3(0.0, 0.0, 0.05))
        models[SHIRT2_OBJ].append(m)

    # SHIRT1_OBJ:
    for _ in range(0, 70):
        m = translate(m, vec3(0.0, 0.0, 0.05))
        models[SHIRT1_OBJ].append(m)
    scene.square_buffers(SHIRT1_OBJ)
    scene.square_buffers(SHIRT2_OBJ)

    # CASHIER2:
    cubes[CASHIER2] = cubesphere(200.0, 1, True)
    m = IDENTITY
    m = translate(m, vec3(-2050.0, -710.0 + 2600.0, -3050.0 + 13550.0))
    m = rotate(m, radians(180.0), Y)
    m = scale(m, vec3(1.0, 1.4, 4.0))
    models[CASHIER2].append(m)
    scene.cube_buffers(CASHIER2)

    # SCREEN:
    cubes[SCREEN] = cubesphere(50.0, 1, True)
    m = IDENTITY
    m = translate(m, vec3(-2050.0, -460.0 + 2600.0, -3050.0 + 13550.0))
    m = rotate(m, radians(189.0), Y)
    m = scale(m, vec3(0.1, 1.6, 2.8))
    models[SCREEN].append(m)
    m = translate(m, vec3(0.0, -35.0, 0.0))
    m = scale(m, vec3(2.0, 0.6, 0.2))
    models[SCREEN].append(m)
    scene.cube_buffers(SCREEN)

    # MIRROR2:
    cubes[MIRROR2] = cubesphere(100.0, 1, False)
    m = IDENTITY
    m = translate(m, vec3(2940.0, -350.0 + 2600.0, -3050.0 + 13150.0))
    m = rotate(m, radians(180.0), Z)
    m = scale(m, vec3(0.1, 8.0, 4.0))
    models[MIRROR2].append(m)
    scene.cube_buffers(MIRROR2)

    # SHOP_BLOOR
    m = IDENTITY
    m = translate(m, vec3(550.0, -280.0 + 2600.0, -2000.0 + 11450.0))
    m = scale(m, vec3(41.0, 9.8, 0.05))
    models[SHOP_BLOOR].append(m)
    m = IDENTITY
    m = translate(m, vec3(-2080.0, 50.0 + 2600.0, -2000.0 + 11450.0))
    m = scale(m, vec3(4.4, 4.0, 0.05))
    models[SHOP_BLOOR].append(m)
    scene.cube_buffers(SHOP_BLOOR)
    # ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
