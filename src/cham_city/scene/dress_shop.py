"""Scene area: dress shop (converted from Scene.cpp by tools/port_scene.py)."""

from __future__ import annotations

from pyglm.glm import radians, rotate, scale, translate, vec3

from ..geometry import cubesphere, cylinder
from .builder import SceneBuilder
from .common import IDENTITY, Y, Z
from .names import (
    CASHIER4,
    CIRCLE_LIGHT_4,
    CLOTHS_PLACE_4,
    DRESS1,
    DRESS2,
    DRESS3,
    DRESS4,
    DRESS_GROUND,
    DRESS_SHOP,
    DRESSING_ROOM,
    MIRROR4,
    SCREEN,
    SHOP_BLOOR,
)


def build(scene: SceneBuilder) -> None:
    cubes, cylinders, models = scene.cubes, scene.cylinders, scene.models
    # GROUND FLOOR::::::::::::::::::::::::::::::::::
    # DRESS_SHOP:
    cubes[DRESS_SHOP] = cubesphere(500.0, 1, False)
    m = IDENTITY
    m = translate(m, vec3(-5030 - 5300.0, -300.0, 10300.0))
    m = rotate(m, radians(-270.0), Y)
    m = scale(m, vec3(3.0, 2.1, 9.0))
    models[DRESS_SHOP].append(m)
    scene.cube_buffers(DRESS_SHOP)

    # DRESS_GROUND
    cubes[DRESS_GROUND] = cubesphere(500.0, 1, False)
    m = IDENTITY
    m = translate(m, vec3(-5030 - 5300.0, -900.0, 10300.0))  # oldZ = -2850 , I added 13150
    m = rotate(m, radians(-270.0), Y)
    m = scale(m, vec3(3.0, 0.005, 9.0))
    models[DRESS_GROUND].append(m)
    cubes[DRESS_GROUND] = cubes[DRESS_GROUND].reversed()
    scene.cube_buffers(DRESS_GROUND)

    # CIRCLE_LIGHT_4:
    cylinders[CIRCLE_LIGHT_4] = cylinder(60.0, 60.0, 10.0, 36, 1, True, 2)
    m = IDENTITY
    m = translate(m, vec3(0.0 - 10650.0, 280.0, 10250.0))
    models[CIRCLE_LIGHT_4].append(m)
    m = translate(m, vec3(-1500.0, 0.0, 0.0))
    models[CIRCLE_LIGHT_4].append(m)
    m = translate(m, vec3(3000.0, 0.0, 0.0))
    models[CIRCLE_LIGHT_4].append(m)
    scene.cylinder_buffers(CIRCLE_LIGHT_4)

    # CLOTHS_PLACE_4:
    cylinders[CLOTHS_PLACE_4] = cylinder(10.0, 10.0, 800.0, 36, 1, True, 1)
    m = IDENTITY
    m = translate(m, vec3(-830.0 - 10700.0, -300.0, -3155.0 + 13150.0))
    m = rotate(m, radians(90.0), Y)
    models[CLOTHS_PLACE_4].append(m)
    m = translate(m, vec3(0.0, 0.0, 900.0))
    models[CLOTHS_PLACE_4].append(m)
    m = translate(m, vec3(0.0, 0.0, 900.0))
    models[CLOTHS_PLACE_4].append(m)
    m = translate(m, vec3(0.0, 0.0, 900.0))
    models[CLOTHS_PLACE_4].append(m)
    scene.cylinder_buffers(CLOTHS_PLACE_4)

    # DRESS:
    m = IDENTITY
    m = translate(m, vec3(-830.0 - 10700.0, -540.0, -3405.0 + 13150.0))
    m = scale(m, vec3(900.0, 600.0, 800.0))
    models[DRESS1].append(m)
    for _ in range(0, 15):
        m = translate(m, vec3(0.0, 0.0, 0.05))
        models[DRESS1].append(m)
    scene.square_buffers(DRESS1)

    m = IDENTITY
    m = translate(m, vec3(35.0 - 10700.0, -580.0, -3405.0 + 13150.0))
    m = scale(m, vec3(900.0, 600.0, 800.0))
    models[DRESS2].append(m)
    for _ in range(0, 15):
        m = translate(m, vec3(0.0, 0.0, 0.05))
        models[DRESS2].append(m)
    scene.square_buffers(DRESS2)

    m = IDENTITY
    m = translate(m, vec3(990.0 - 10700.0, -480.0, -3405.0 + 13150.0))
    m = scale(m, vec3(900.0, 600.0, 800.0))
    models[DRESS3].append(m)
    for _ in range(0, 15):
        m = translate(m, vec3(0.0, 0.0, 0.05))
        models[DRESS3].append(m)
    scene.square_buffers(DRESS3)

    m = IDENTITY
    m = translate(m, vec3(1875.0 - 10700.0, -480.0, -3405.0 + 13150.0))
    m = scale(m, vec3(900.0, 600.0, 800.0))
    models[DRESS4].append(m)
    for _ in range(0, 15):
        m = translate(m, vec3(0.0, 0.0, 0.05))
        models[DRESS4].append(m)
    scene.square_buffers(DRESS4)

    # CASHIER4:
    cubes[CASHIER4] = cubesphere(200.0, 1, True)
    m = IDENTITY
    m = translate(m, vec3(-2050.0 - 3350.0 - 5350.0, -710.0, -2750.0 + 13550.0))
    m = rotate(m, radians(270.0), Y)
    m = scale(m, vec3(1.0, 1.4, 4.0))
    models[CASHIER4].append(m)
    scene.cube_buffers(CASHIER4)

    # SCREEN:
    m = IDENTITY
    m = translate(m, vec3(-2050.0 - 3350.0 - 5350.0, -460.0, -2750.0 + 13550.0))
    m = rotate(m, radians(120.0), Y)
    m = scale(m, vec3(0.1, 1.6, 2.8))
    models[SCREEN].append(m)
    m = translate(m, vec3(0.0, -35.0, 0.0))
    m = scale(m, vec3(2.0, 0.6, 0.2))
    models[SCREEN].append(m)
    scene.cube_buffers(SCREEN)

    # DRESSING_ROOM:
    cubes[DRESSING_ROOM] = cubesphere(200.0, 1, True)
    m = IDENTITY
    m = translate(m, vec3(-3860.0 - 3350.0 - 5350.0, -300.0, -3580.0 + 13550.0))
    m = rotate(m, radians(180.0), Y)
    m = scale(m, vec3(3.0, 5.2, 1.0))
    models[DRESSING_ROOM].append(m)
    scene.cube_buffers(DRESSING_ROOM)

    # MIRROR4:
    cubes[MIRROR4] = cubesphere(100.0, 1, False)
    m = IDENTITY
    m = translate(m, vec3(2940.0 - 10700.0, -350.0, -2550.0 + 13150.0))
    m = rotate(m, radians(180.0), Z)
    m = scale(m, vec3(0.1, 8.0, 4.0))
    models[MIRROR4].append(m)
    scene.cube_buffers(MIRROR4)

    # SHOP_BLOOR
    m = IDENTITY
    m = translate(m, vec3(100.0 - 3350.0 - 5350.0, -280.0, -2000.0 + 11450.0))
    m = scale(m, vec3(15.0, 9.8, 0.05))
    models[SHOP_BLOOR].append(m)
    m = IDENTITY
    m = translate(m, vec3(-3450.0 - 3350.0 - 5350.0, -280.0, -2000.0 + 11450.0))
    m = scale(m, vec3(15.0, 9.8, 0.05))
    models[SHOP_BLOOR].append(m)
    m = IDENTITY
    m = translate(m, vec3(-1670.0 - 3350.0 - 5350.0, 150.0, -2000.0 + 11450.0))
    m = scale(m, vec3(15.6, 2.8, 0.05))
    models[SHOP_BLOOR].append(m)
    scene.cube_buffers(SHOP_BLOOR)

    # -----------------------------------------------------------------------------------------------------
    # FIRST FLOOR::::::::::::::::::::::::::::::::::
    # DRESS_SHOP:
    cubes[DRESS_SHOP] = cubesphere(500.0, 1, False)
    m = IDENTITY
    m = translate(m, vec3(-5030 - 5300.0, -300.0 + 1300.0, 10300.0))
    m = rotate(m, radians(-270.0), Y)
    m = scale(m, vec3(3.0, 2.1, 9.0))
    models[DRESS_SHOP].append(m)
    scene.cube_buffers(DRESS_SHOP)

    # DRESS_GROUND
    m = IDENTITY
    m = translate(m, vec3(-5030 - 5300.0, -900.0 + 1300.0, 10300.0))  # oldZ = -2850 , I added 13150
    m = rotate(m, radians(-270.0), Y)
    m = scale(m, vec3(3.0, 0.005, 9.0))
    models[DRESS_GROUND].append(m)
    scene.cube_buffers(DRESS_GROUND)

    # CIRCLE_LIGHT_4:
    cylinders[CIRCLE_LIGHT_4] = cylinder(60.0, 60.0, 10.0, 36, 1, True, 2)
    m = IDENTITY
    m = translate(m, vec3(0.0 - 10650.0, 280.0 + 1300.0, 10250.0))
    models[CIRCLE_LIGHT_4].append(m)
    m = translate(m, vec3(-1500.0, 0.0, 0.0))
    models[CIRCLE_LIGHT_4].append(m)
    m = translate(m, vec3(3000.0, 0.0, 0.0))
    models[CIRCLE_LIGHT_4].append(m)
    scene.cylinder_buffers(CIRCLE_LIGHT_4)

    # CLOTHS_PLACE_4:
    cylinders[CLOTHS_PLACE_4] = cylinder(10.0, 10.0, 800.0, 36, 1, True, 1)
    m = IDENTITY
    m = translate(m, vec3(-830.0 - 10700.0, -300.0 + 1300.0, -3155.0 + 13150.0))
    m = rotate(m, radians(90.0), Y)
    models[CLOTHS_PLACE_4].append(m)
    m = translate(m, vec3(0.0, 0.0, 900.0))
    models[CLOTHS_PLACE_4].append(m)
    m = translate(m, vec3(0.0, 0.0, 900.0))
    models[CLOTHS_PLACE_4].append(m)
    m = translate(m, vec3(0.0, 0.0, 900.0))
    models[CLOTHS_PLACE_4].append(m)
    scene.cylinder_buffers(CLOTHS_PLACE_4)

    # DRESS:
    m = IDENTITY
    m = translate(m, vec3(-830.0 - 10700.0, -540.0 + 1300.0, -3405.0 + 13150.0))
    m = scale(m, vec3(900.0, 600.0, 800.0))
    models[DRESS1].append(m)
    for _ in range(0, 15):
        m = translate(m, vec3(0.0, 0.0, 0.05))
        models[DRESS1].append(m)
    scene.square_buffers(DRESS1)

    m = IDENTITY
    m = translate(m, vec3(35.0 - 10700.0, -580.0 + 1300.0, -3405.0 + 13150.0))
    m = scale(m, vec3(900.0, 600.0, 800.0))
    models[DRESS2].append(m)
    for _ in range(0, 15):
        m = translate(m, vec3(0.0, 0.0, 0.05))
        models[DRESS2].append(m)
    scene.square_buffers(DRESS2)

    m = IDENTITY
    m = translate(m, vec3(990.0 - 10700.0, -480.0 + 1300.0, -3405.0 + 13150.0))
    m = scale(m, vec3(900.0, 600.0, 800.0))
    models[DRESS3].append(m)
    for _ in range(0, 15):
        m = translate(m, vec3(0.0, 0.0, 0.05))
        models[DRESS3].append(m)
    scene.square_buffers(DRESS3)

    m = IDENTITY
    m = translate(m, vec3(1875.0 - 10700.0, -480.0 + 1300.0, -3405.0 + 13150.0))
    m = scale(m, vec3(900.0, 600.0, 800.0))
    models[DRESS4].append(m)
    for _ in range(0, 15):
        m = translate(m, vec3(0.0, 0.0, 0.05))
        models[DRESS4].append(m)
    scene.square_buffers(DRESS4)

    # CASHIER4:
    cubes[CASHIER4] = cubesphere(200.0, 1, True)
    m = IDENTITY
    m = translate(m, vec3(-2050.0 - 3350.0 - 5350.0, -710.0 + 1300.0, -2750.0 + 13550.0))
    m = rotate(m, radians(270.0), Y)
    m = scale(m, vec3(1.0, 1.4, 4.0))
    models[CASHIER4].append(m)
    scene.cube_buffers(CASHIER4)

    # SCREEN:
    m = IDENTITY
    m = translate(m, vec3(-2050.0 - 3350.0 - 5350.0, -460.0 + 1300.0, -2750.0 + 13550.0))
    m = rotate(m, radians(120.0), Y)
    m = scale(m, vec3(0.1, 1.6, 2.8))
    models[SCREEN].append(m)
    m = translate(m, vec3(0.0, -35.0, 0.0))
    m = scale(m, vec3(2.0, 0.6, 0.2))
    models[SCREEN].append(m)
    scene.cube_buffers(SCREEN)

    # DRESSING_ROOM:
    cubes[DRESSING_ROOM] = cubesphere(200.0, 1, True)
    m = IDENTITY
    m = translate(m, vec3(-3860.0 - 3350.0 - 5350.0, -300.0 + 1300.0, -3580.0 + 13550.0))
    m = rotate(m, radians(180.0), Y)
    m = scale(m, vec3(3.0, 5.2, 1.0))
    models[DRESSING_ROOM].append(m)
    scene.cube_buffers(DRESSING_ROOM)

    # MIRROR4:
    cubes[MIRROR4] = cubesphere(100.0, 1, False)
    m = IDENTITY
    m = translate(m, vec3(2940.0 - 10700.0, -350.0 + 1300.0, -2550.0 + 13150.0))
    m = rotate(m, radians(180.0), Z)
    m = scale(m, vec3(0.1, 8.0, 4.0))
    models[MIRROR4].append(m)
    scene.cube_buffers(MIRROR4)

    # SHOP_BLOOR
    m = IDENTITY
    m = translate(m, vec3(100.0 - 3350.0 - 5350.0, -280.0 + 1300.0, -2000.0 + 11450.0))
    m = scale(m, vec3(15.0, 9.8, 0.05))
    models[SHOP_BLOOR].append(m)
    m = IDENTITY
    m = translate(m, vec3(-3450.0 - 3350.0 - 5350.0, -280.0 + 1300.0, -2000.0 + 11450.0))
    m = scale(m, vec3(15.0, 9.8, 0.05))
    models[SHOP_BLOOR].append(m)
    m = IDENTITY
    m = translate(m, vec3(-1670.0 - 3350.0 - 5350.0, 150.0 + 1300.0, -2000.0 + 11450.0))
    m = scale(m, vec3(15.6, 2.8, 0.05))
    models[SHOP_BLOOR].append(m)
    scene.cube_buffers(SHOP_BLOOR)
    # --------------------------------------------------------------------------------------------------------
    # SECOND FLOOR::::::::::::::::::::::::::::::::::
    # DRESS_SHOP:
    cubes[DRESS_SHOP] = cubesphere(500.0, 1, False)
    m = IDENTITY
    m = translate(m, vec3(-5030 - 5300.0, -300.0 + 2600.0, 10300.0))
    m = rotate(m, radians(-270.0), Y)
    m = scale(m, vec3(3.0, 2.1, 9.0))
    models[DRESS_SHOP].append(m)
    scene.cube_buffers(DRESS_SHOP)

    # DRESS_GROUND
    m = IDENTITY
    m = translate(m, vec3(-5030 - 5300.0, -900.0 + 2600.0, 10300.0))  # oldZ = -2850 , I added 13150
    m = rotate(m, radians(-270.0), Y)
    m = scale(m, vec3(3.0, 0.005, 9.0))
    models[DRESS_GROUND].append(m)
    scene.cube_buffers(DRESS_GROUND)

    # CIRCLE_LIGHT_4:
    cylinders[CIRCLE_LIGHT_4] = cylinder(60.0, 60.0, 10.0, 36, 1, True, 2)
    m = IDENTITY
    m = translate(m, vec3(0.0 - 10650.0, 280.0 + 2600.0, 10250.0))
    models[CIRCLE_LIGHT_4].append(m)
    m = translate(m, vec3(-1500.0, 0.0, 0.0))
    models[CIRCLE_LIGHT_4].append(m)
    m = translate(m, vec3(3000.0, 0.0, 0.0))
    models[CIRCLE_LIGHT_4].append(m)
    scene.cylinder_buffers(CIRCLE_LIGHT_4)

    # CLOTHS_PLACE_4:
    cylinders[CLOTHS_PLACE_4] = cylinder(10.0, 10.0, 800.0, 36, 1, True, 1)
    m = IDENTITY
    m = translate(m, vec3(-830.0 - 10700.0, -300.0 + 2600.0, -3155.0 + 13150.0))
    m = rotate(m, radians(90.0), Y)
    models[CLOTHS_PLACE_4].append(m)
    m = translate(m, vec3(0.0, 0.0, 900.0))
    models[CLOTHS_PLACE_4].append(m)
    m = translate(m, vec3(0.0, 0.0, 900.0))
    models[CLOTHS_PLACE_4].append(m)
    m = translate(m, vec3(0.0, 0.0, 900.0))
    models[CLOTHS_PLACE_4].append(m)
    scene.cylinder_buffers(CLOTHS_PLACE_4)

    # DRESS:
    m = IDENTITY
    m = translate(m, vec3(-830.0 - 10700.0, -540.0 + 2600.0, -3405.0 + 13150.0))
    m = scale(m, vec3(900.0, 600.0, 800.0))
    models[DRESS1].append(m)
    for _ in range(0, 15):
        m = translate(m, vec3(0.0, 0.0, 0.05))
        models[DRESS1].append(m)
    scene.square_buffers(DRESS1)

    m = IDENTITY
    m = translate(m, vec3(35.0 - 10700.0, -580.0 + 2600.0, -3405.0 + 13150.0))
    m = scale(m, vec3(900.0, 600.0, 800.0))
    models[DRESS2].append(m)
    for _ in range(0, 15):
        m = translate(m, vec3(0.0, 0.0, 0.05))
        models[DRESS2].append(m)
    scene.square_buffers(DRESS2)

    m = IDENTITY
    m = translate(m, vec3(990.0 - 10700.0, -480.0 + 2600.0, -3405.0 + 13150.0))
    m = scale(m, vec3(900.0, 600.0, 800.0))
    models[DRESS3].append(m)
    for _ in range(0, 15):
        m = translate(m, vec3(0.0, 0.0, 0.05))
        models[DRESS3].append(m)
    scene.square_buffers(DRESS3)

    m = IDENTITY
    m = translate(m, vec3(1875.0 - 10700.0, -480.0 + 2600.0, -3405.0 + 13150.0))
    m = scale(m, vec3(900.0, 600.0, 800.0))
    models[DRESS4].append(m)
    for _ in range(0, 15):
        m = translate(m, vec3(0.0, 0.0, 0.05))
        models[DRESS4].append(m)
    scene.square_buffers(DRESS4)

    # CASHIER4:
    cubes[CASHIER4] = cubesphere(200.0, 1, True)
    m = IDENTITY
    m = translate(m, vec3(-2050.0 - 3350.0 - 5350.0, -710.0 + 2600.0, -2750.0 + 13550.0))
    m = rotate(m, radians(270.0), Y)
    m = scale(m, vec3(1.0, 1.4, 4.0))
    models[CASHIER4].append(m)
    scene.cube_buffers(CASHIER4)

    # SCREEN:
    m = IDENTITY
    m = translate(m, vec3(-2050.0 - 3350.0 - 5350.0, -460.0 + 2600.0, -2750.0 + 13550.0))
    m = rotate(m, radians(120.0), Y)
    m = scale(m, vec3(0.1, 1.6, 2.8))
    models[SCREEN].append(m)
    m = translate(m, vec3(0.0, -35.0, 0.0))
    m = scale(m, vec3(2.0, 0.6, 0.2))
    models[SCREEN].append(m)
    scene.cube_buffers(SCREEN)

    # DRESSING_ROOM:
    cubes[DRESSING_ROOM] = cubesphere(200.0, 1, True)
    m = IDENTITY
    m = translate(m, vec3(-3860.0 - 3350.0 - 5350.0, -300.0 + 2600.0, -3580.0 + 13550.0))
    m = rotate(m, radians(180.0), Y)
    m = scale(m, vec3(3.0, 5.2, 1.0))
    models[DRESSING_ROOM].append(m)
    scene.cube_buffers(DRESSING_ROOM)

    # MIRROR4:
    cubes[MIRROR4] = cubesphere(100.0, 1, False)
    m = IDENTITY
    m = translate(m, vec3(2940.0 - 10700.0, -350.0 + 2600.0, -2550.0 + 13150.0))
    m = rotate(m, radians(180.0), Z)
    m = scale(m, vec3(0.1, 8.0, 4.0))
    models[MIRROR4].append(m)
    scene.cube_buffers(MIRROR4)

    # SHOP_BLOOR
    m = IDENTITY
    m = translate(m, vec3(100.0 - 3350.0 - 5350.0, -280.0 + 2600.0, -2000.0 + 11450.0))
    m = scale(m, vec3(15.0, 9.8, 0.05))
    models[SHOP_BLOOR].append(m)
    m = IDENTITY
    m = translate(m, vec3(-3450.0 - 3350.0 - 5350.0, -280.0 + 2600.0, -2000.0 + 11450.0))
    m = scale(m, vec3(15.0, 9.8, 0.05))
    models[SHOP_BLOOR].append(m)
    m = IDENTITY
    m = translate(m, vec3(-1670.0 - 3350.0 - 5350.0, 150.0 + 2600.0, -2000.0 + 11450.0))
    m = scale(m, vec3(15.6, 2.8, 0.05))
    models[SHOP_BLOOR].append(m)
    scene.cube_buffers(SHOP_BLOOR)

    # ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
