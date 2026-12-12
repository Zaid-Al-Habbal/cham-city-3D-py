"""Scene area: shoes shop (converted from Scene.cpp by tools/port_scene.py)."""

from __future__ import annotations

from pyglm.glm import radians, rotate, scale, translate, vec3

from ..geometry import cubesphere
from .builder import SceneBuilder
from .common import IDENTITY, Y, frange
from .names import (
    CASHIER3,
    SCREEN,
    SHOE1,
    SHOE2,
    SHOE3,
    SHOE4,
    SHOE5,
    SHOE6,
    SHOES_GROUND,
    SHOES_SHOP,
    SHOP_BLOOR,
    SMALL_ROOF,
    SQUARE_LIGHT,
)


def build(scene: SceneBuilder) -> None:
    cubes, models = scene.cubes, scene.models
    # SHOES_SHOP:::::::::::::::::::::::::::::::

    # Ground Floor:+++++++++++++++++++++++++++++++++++++++++++++++++
    cubes[SHOES_SHOP] = cubesphere(500.0, 1, False)
    m = IDENTITY
    m = translate(m, vec3(320.0 - 5350.0, -300.0, 10300.0))  # oldZ = -2850 , I added 13150
    m = rotate(m, radians(-270.0), Y)
    m = scale(m, vec3(3.0, 2.1, 9.2))
    models[SHOES_SHOP].append(m)
    scene.cube_buffers(SHOES_SHOP)

    # SHOES_GROUND
    cubes[SHOES_GROUND] = cubesphere(500.0, 1, False)
    m = IDENTITY
    m = translate(m, vec3(320.0 - 5350.0, -900.0, 10300.0))  # oldZ = -2850 , I added 13150
    m = rotate(m, radians(-270.0), Y)
    m = scale(m, vec3(3.0, 0.005, 9.2))
    models[SHOES_GROUND].append(m)
    cubes[SHOES_GROUND] = cubes[SHOES_GROUND].reversed()
    scene.cube_buffers(SHOES_GROUND)

    # SQUARE_LIGHT:
    cubes[SQUARE_LIGHT] = cubesphere(200.0, 1, True)
    cubes[SQUARE_LIGHT] = cubes[SQUARE_LIGHT].reversed()
    m = IDENTITY
    m = translate(m, vec3(0.0 - 5350.0, 280.0, 10250.0))
    m = scale(m, vec3(1.2, 0.1, 1.2))
    models[SQUARE_LIGHT].append(m)
    m = translate(m, vec3(-1500.0, 0.0, 0.0))
    models[SQUARE_LIGHT].append(m)
    m = translate(m, vec3(3000.0, 0.0, 0.0))
    models[SQUARE_LIGHT].append(m)
    scene.cube_buffers(SQUARE_LIGHT)

    # CASHIER3:
    cubes[CASHIER3] = cubesphere(200.0, 1, True)
    m = IDENTITY
    m = translate(m, vec3(-2050.0 - 3350.0, -710.0, -3050.0 + 13550.0))
    m = rotate(m, radians(270.0), Y)
    m = scale(m, vec3(1.0, 1.4, 4.0))
    models[CASHIER3].append(m)
    scene.cube_buffers(CASHIER3)

    # SCREEN:
    m = IDENTITY
    m = translate(m, vec3(-2050.0 - 3350.0, -460.0, -3050.0 + 13550.0))
    m = rotate(m, radians(278.0), Y)
    m = scale(m, vec3(0.1, 1.6, 2.8))
    models[SCREEN].append(m)
    m = translate(m, vec3(0.0, -35.0, 0.0))
    m = scale(m, vec3(2.0, 0.6, 0.2))
    models[SCREEN].append(m)
    scene.cube_buffers(SCREEN)

    # SHOP_BLOOR
    m = IDENTITY
    m = translate(m, vec3(100.0 - 3350.0, -280.0, -2000.0 + 11450.0))
    m = scale(m, vec3(15.0, 9.8, 0.05))
    models[SHOP_BLOOR].append(m)
    m = IDENTITY
    m = translate(m, vec3(-3450.0 - 3350.0, -280.0, -2000.0 + 11450.0))
    m = scale(m, vec3(15.0, 9.8, 0.05))
    models[SHOP_BLOOR].append(m)
    m = IDENTITY
    m = translate(m, vec3(-1670.0 - 3350.0, 150.0, -2000.0 + 11450.0))
    m = scale(m, vec3(15.6, 2.8, 0.05))
    models[SHOP_BLOOR].append(m)

    scene.cube_buffers(SHOP_BLOOR)

    # SMALL_ROOF:
    cubes[SMALL_ROOF] = cubesphere(100.0, 1, False)
    m = IDENTITY
    m = translate(m, vec3(-1600.0 - 3350.0, 20.0, -300.0 + 11450.0))
    m = scale(m, vec3(40.0, 0.4, 0.5))
    models[SMALL_ROOF].append(m)
    m = translate(m, vec3(0.0, -700.0, 0.0))
    models[SMALL_ROOF].append(m)
    m = translate(m, vec3(0.0, -700.0, 0.0))
    models[SMALL_ROOF].append(m)
    # LEFT SMALL_ROOF:
    m = IDENTITY
    m = translate(m, vec3(950.0 - 3350.0, 20.0, -1000.0 + 11450.0))
    m = rotate(m, radians(90.0), Y)
    m = scale(m, vec3(10.0, 0.4, 0.5))
    models[SMALL_ROOF].append(m)
    m = translate(m, vec3(0.0, -700.0, 0.0))
    models[SMALL_ROOF].append(m)
    m = translate(m, vec3(0.0, -700.0, 0.0))
    models[SMALL_ROOF].append(m)

    # RIGHT:
    m = IDENTITY
    m = translate(m, vec3(-4300.0 - 3350.0, 20.0, -1000.0 + 11450.0))
    m = rotate(m, radians(90.0), Y)
    m = scale(m, vec3(10.0, 0.4, 0.5))
    models[SMALL_ROOF].append(m)
    m = translate(m, vec3(0.0, -700.0, 0.0))
    models[SMALL_ROOF].append(m)
    m = translate(m, vec3(0.0, -700.0, 0.0))
    models[SMALL_ROOF].append(m)
    scene.cube_buffers(SMALL_ROOF)

    # SHOE1 SHOE2 SHOE3
    m = IDENTITY
    m = translate(m, vec3(600.0 - 3350.0, 130.0, -300.0 + 11450.0))
    m = scale(m, vec3(200.0, 200.0, 100.0))
    models[SHOE1].append(m)
    cur = translate(m, vec3(-2.0, 0.0, 0.0))
    models[SHOE2].append(cur)
    for _ in range(0, 5):
        m = translate(m, vec3(-4.0, 0.0, 0.0))
        models[SHOE1].append(m)
        cur = translate(cur, vec3(-4.0, 0.0, 0.0))
        models[SHOE2].append(cur)
    m = IDENTITY
    m = translate(m, vec3(600.0 - 3350.0, -150.0, -300.0 + 11450.0))
    m = scale(m, vec3(200.0, 200.0, 100.0))
    cur = translate(m, vec3(-2.0, 0.0, 0.0))
    models[SHOE2].append(cur)
    models[SHOE3].append(m)
    for _ in range(0, 5):
        cur = translate(cur, vec3(-4.0, 0.0, 0.0))
        models[SHOE2].append(cur)
        m = translate(m, vec3(-4.0, 0.0, 0.0))
        models[SHOE3].append(m)
    m = IDENTITY
    m = translate(m, vec3(600.0 - 3350.0, -430.0, -300.0 + 11450.0))
    m = scale(m, vec3(200.0, 200.0, 100.0))
    cur = translate(m, vec3(-2.0, 0.0, 0.0))
    models[SHOE1].append(cur)
    models[SHOE3].append(m)
    for _ in range(0, 5):
        m = translate(m, vec3(-4.0, 0.0, 0.0))
        models[SHOE3].append(m)
        cur = translate(cur, vec3(-4.0, 0.0, 0.0))
        models[SHOE1].append(cur)
    # SHOE4:
    scene.load_model(SHOE4, "shoe4")
    m = IDENTITY
    m = translate(m, vec3(-2400.0, 70.0, 10000.0))
    m = rotate(m, radians(90.0), Y)
    m = scale(m, vec3(300.0, 300.0, 300.0))
    models[SHOE4].append(m)
    for i in frange(200.0, 1000.0, 200.0):
        m = IDENTITY
        m = translate(m, vec3(-2400.0, 70.0, 10000.0 + i))
        m = rotate(m, radians(90.0), Y)
        m = scale(m, vec3(300.0, 300.0, 300.0))
        models[SHOE4].append(m)
    m = IDENTITY
    m = translate(m, vec3(-7600.0, 70.0, 10000.0))
    m = rotate(m, radians(90.0), Y)
    m = scale(m, vec3(300.0, 300.0, 300.0))
    models[SHOE4].append(m)
    for i in frange(200.0, 1000.0, 200.0):
        m = IDENTITY
        m = translate(m, vec3(-7600.0, 70.0, 10000.0 + i))
        m = rotate(m, radians(90.0), Y)
        m = scale(m, vec3(300.0, 300.0, 300.0))
        models[SHOE4].append(m)
    scene.model_buffers(SHOE4)

    # SHOE5:
    scene.load_model(SHOE5, "shoe5")
    m = IDENTITY
    m = translate(m, vec3(-2450.0, -220.0, 10000.0))
    m = rotate(m, radians(90.0), Y)
    m = scale(m, vec3(25.0, 25.0, 25.0))
    models[SHOE5].append(m)
    for i in frange(200.0, 1000.0, 200.0):
        m = IDENTITY
        m = translate(m, vec3(-2450.0, -220.0, 10000.0 + i))
        m = rotate(m, radians(90.0), Y)
        m = scale(m, vec3(25.0, 25.0, 25.0))
        models[SHOE5].append(m)
    m = IDENTITY
    m = translate(m, vec3(-7600.0, -220.0, 10000.0))
    m = rotate(m, radians(90.0), Y)
    m = scale(m, vec3(25.0, 25.0, 25.0))
    models[SHOE5].append(m)
    for i in frange(200.0, 1000.0, 200.0):
        m = IDENTITY
        m = translate(m, vec3(-7600.0, -220.0, 10000.0 + i))
        m = rotate(m, radians(90.0), Y)
        m = scale(m, vec3(25.0, 25.0, 25.0))
        models[SHOE5].append(m)
    scene.model_buffers(SHOE5)

    # SHOE6:
    scene.load_model(SHOE6, "shoe5")
    m = IDENTITY
    m = translate(m, vec3(-2450.0, -500.0, 10000.0))
    m = rotate(m, radians(90.0), Y)
    m = scale(m, vec3(25.0, 25.0, 25.0))
    models[SHOE6].append(m)
    for i in frange(200.0, 1000.0, 200.0):
        m = IDENTITY
        m = translate(m, vec3(-2450.0, -500.0, 10000.0 + i))
        m = rotate(m, radians(90.0), Y)
        m = scale(m, vec3(25.0, 25.0, 25.0))
        models[SHOE6].append(m)
    m = IDENTITY
    m = translate(m, vec3(-7600.0, -500.0, 10000.0))
    m = rotate(m, radians(90.0), Y)
    m = scale(m, vec3(25.0, 25.0, 25.0))
    models[SHOE6].append(m)
    for i in frange(200.0, 1000.0, 200.0):
        m = IDENTITY
        m = translate(m, vec3(-7600.0, -500.0, 10000.0 + i))
        m = rotate(m, radians(90.0), Y)
        m = scale(m, vec3(25.0, 25.0, 25.0))
        models[SHOE6].append(m)
    scene.model_buffers(SHOE6)

    # First Floor:+++++++++++++++++++++++++++++++++++++++++++++++++
    cubes[SHOES_SHOP] = cubesphere(500.0, 1, False)
    m = IDENTITY
    m = translate(m, vec3(320.0 - 5350.0, -300.0 + 1300.0, 10300.0))
    m = rotate(m, radians(-270.0), Y)
    m = scale(m, vec3(3.0, 2.1, 9.2))
    models[SHOES_SHOP].append(m)
    scene.cube_buffers(SHOES_SHOP)

    # SHOES_GROUND
    m = IDENTITY
    m = translate(m, vec3(320.0 - 5350.0, -900.0 + 1300.0, 10300.0))  # oldZ = -2850 , I added 13150
    m = rotate(m, radians(-270.0), Y)
    m = scale(m, vec3(3.0, 0.005, 9.2))
    models[SHOES_GROUND].append(m)
    scene.cube_buffers(SHOES_GROUND)

    # SQUARE_LIGHT:
    cubes[SQUARE_LIGHT] = cubesphere(200.0, 1, True)
    cubes[SQUARE_LIGHT] = cubes[SQUARE_LIGHT].reversed()
    m = IDENTITY
    m = translate(m, vec3(0.0 - 5350.0, 280.0 + 1300.0, 10250.0))
    m = scale(m, vec3(1.2, 0.1, 1.2))
    models[SQUARE_LIGHT].append(m)
    m = translate(m, vec3(-1500.0, 0.0, 0.0))
    models[SQUARE_LIGHT].append(m)
    m = translate(m, vec3(3000.0, 0.0, 0.0))
    models[SQUARE_LIGHT].append(m)
    scene.cube_buffers(SQUARE_LIGHT)

    # CASHIER3:
    cubes[CASHIER3] = cubesphere(200.0, 1, True)
    m = IDENTITY
    m = translate(m, vec3(-2050.0 - 3350.0, -710.0 + 1300.0, -3050.0 + 13550.0))
    m = rotate(m, radians(270.0), Y)
    m = scale(m, vec3(1.0, 1.4, 4.0))
    models[CASHIER3].append(m)
    scene.cube_buffers(CASHIER3)

    # SCREEN:
    m = IDENTITY
    m = translate(m, vec3(-2050.0 - 3350.0, -460.0 + 1300.0, -3050.0 + 13550.0))
    m = rotate(m, radians(278.0), Y)
    m = scale(m, vec3(0.1, 1.6, 2.8))
    models[SCREEN].append(m)
    m = translate(m, vec3(0.0, -35.0, 0.0))
    m = scale(m, vec3(2.0, 0.6, 0.2))
    models[SCREEN].append(m)
    scene.cube_buffers(SCREEN)

    # SHOP_BLOOR
    m = IDENTITY
    m = translate(m, vec3(100.0 - 3350.0, -280.0 + 1300.0, -2000.0 + 11450.0))
    m = scale(m, vec3(15.0, 9.8, 0.05))
    models[SHOP_BLOOR].append(m)
    m = IDENTITY
    m = translate(m, vec3(-3450.0 - 3350.0, -280.0 + 1300.0, -2000.0 + 11450.0))
    m = scale(m, vec3(15.0, 9.8, 0.05))
    models[SHOP_BLOOR].append(m)
    m = IDENTITY
    m = translate(m, vec3(-1670.0 - 3350.0, 150.0 + 1300.0, -2000.0 + 11450.0))
    m = scale(m, vec3(15.6, 2.8, 0.05))
    models[SHOP_BLOOR].append(m)

    scene.cube_buffers(SHOP_BLOOR)

    # SMALL_ROOF:
    cubes[SMALL_ROOF] = cubesphere(100.0, 1, False)
    m = IDENTITY
    m = translate(m, vec3(-1600.0 - 3350.0, 20.0 + 1300.0, -300.0 + 11450.0))
    m = scale(m, vec3(40.0, 0.4, 0.5))
    models[SMALL_ROOF].append(m)
    m = translate(m, vec3(0.0, -700.0, 0.0))
    models[SMALL_ROOF].append(m)
    m = translate(m, vec3(0.0, -700.0, 0.0))
    models[SMALL_ROOF].append(m)
    scene.cube_buffers(SMALL_ROOF)
    # LEFT SMALL_ROOF:
    m = IDENTITY
    m = translate(m, vec3(950.0 - 3350.0, 20.0 + 1300.0, -1000.0 + 11450.0))
    m = rotate(m, radians(90.0), Y)
    m = scale(m, vec3(10.0, 0.4, 0.5))
    models[SMALL_ROOF].append(m)
    m = translate(m, vec3(0.0, -700.0, 0.0))
    models[SMALL_ROOF].append(m)
    m = translate(m, vec3(0.0, -700.0, 0.0))
    models[SMALL_ROOF].append(m)

    # RIGHT:
    m = IDENTITY
    m = translate(m, vec3(-4300.0 - 3350.0, 20.0 + 1300.0, -1000.0 + 11450.0))
    m = rotate(m, radians(90.0), Y)
    m = scale(m, vec3(10.0, 0.4, 0.5))
    models[SMALL_ROOF].append(m)
    m = translate(m, vec3(0.0, -700.0, 0.0))
    models[SMALL_ROOF].append(m)
    m = translate(m, vec3(0.0, -700.0, 0.0))
    models[SMALL_ROOF].append(m)
    scene.cube_buffers(SMALL_ROOF)

    # SHOE1 SHOE2 SHOE3
    m = IDENTITY
    m = translate(m, vec3(600.0 - 3350.0, 130.0 + 1300.0, -300.0 + 11450.0))
    m = scale(m, vec3(200.0, 200.0, 100.0))
    models[SHOE1].append(m)
    cur = translate(m, vec3(-2.0, 0.0, 0.0))
    models[SHOE2].append(cur)
    for _ in range(0, 5):
        m = translate(m, vec3(-4.0, 0.0, 0.0))
        models[SHOE1].append(m)
        cur = translate(cur, vec3(-4.0, 0.0, 0.0))
        models[SHOE2].append(cur)
    m = IDENTITY
    m = translate(m, vec3(600.0 - 3350.0, -150.0 + 1300.0, -300.0 + 11450.0))
    m = scale(m, vec3(200.0, 200.0, 100.0))
    cur = translate(m, vec3(-2.0, 0.0, 0.0))
    models[SHOE2].append(cur)
    models[SHOE3].append(m)
    for _ in range(0, 5):
        cur = translate(cur, vec3(-4.0, 0.0, 0.0))
        models[SHOE2].append(cur)
        m = translate(m, vec3(-4.0, 0.0, 0.0))
        models[SHOE3].append(m)
    m = IDENTITY
    m = translate(m, vec3(600.0 - 3350.0, -430.0 + 1300.0, -300.0 + 11450.0))
    m = scale(m, vec3(200.0, 200.0, 100.0))
    cur = translate(m, vec3(-2.0, 0.0, 0.0))
    models[SHOE1].append(cur)
    models[SHOE3].append(m)
    for _ in range(0, 5):
        m = translate(m, vec3(-4.0, 0.0, 0.0))
        models[SHOE3].append(m)
        cur = translate(cur, vec3(-4.0, 0.0, 0.0))
        models[SHOE1].append(cur)

    # Second Floor:+++++++++++++++++++++++++++++++++++++++++++++++++
    cubes[SHOES_SHOP] = cubesphere(500.0, 1, False)
    m = IDENTITY
    m = translate(m, vec3(320.0 - 5350.0, -300.0 + 2600.0, 10300.0))
    m = rotate(m, radians(-270.0), Y)
    m = scale(m, vec3(3.0, 2.1, 9.2))
    models[SHOES_SHOP].append(m)
    scene.cube_buffers(SHOES_SHOP)

    # SHOES_GROUND
    m = IDENTITY
    m = translate(m, vec3(320.0 - 5350.0, -900.0 + 2600.0, 10300.0))  # oldZ = -2850 , I added 13150
    m = rotate(m, radians(-270.0), Y)
    m = scale(m, vec3(3.0, 0.005, 9.2))
    models[SHOES_GROUND].append(m)
    scene.cube_buffers(SHOES_GROUND)

    # SQUARE_LIGHT:
    cubes[SQUARE_LIGHT] = cubesphere(200.0, 1, True)
    cubes[SQUARE_LIGHT] = cubes[SQUARE_LIGHT].reversed()
    m = IDENTITY
    m = translate(m, vec3(0.0 - 5350.0, 280.0 + 2600.0, 10250.0))
    m = scale(m, vec3(1.2, 0.1, 1.2))
    models[SQUARE_LIGHT].append(m)
    m = translate(m, vec3(-1500.0, 0.0, 0.0))
    models[SQUARE_LIGHT].append(m)
    m = translate(m, vec3(3000.0, 0.0, 0.0))
    models[SQUARE_LIGHT].append(m)
    scene.cube_buffers(SQUARE_LIGHT)

    # CASHIER3:
    cubes[CASHIER3] = cubesphere(200.0, 1, True)
    m = IDENTITY
    m = translate(m, vec3(-2050.0 - 3350.0, -710.0 + 2600.0, -3050.0 + 13550.0))
    m = rotate(m, radians(270.0), Y)
    m = scale(m, vec3(1.0, 1.4, 4.0))
    models[CASHIER3].append(m)
    scene.cube_buffers(CASHIER3)

    # SCREEN:
    m = IDENTITY
    m = translate(m, vec3(-2050.0 - 3350.0, -460.0 + 2600.0, -3050.0 + 13550.0))
    m = rotate(m, radians(278.0), Y)
    m = scale(m, vec3(0.1, 1.6, 2.8))
    models[SCREEN].append(m)
    m = translate(m, vec3(0.0, -35.0, 0.0))
    m = scale(m, vec3(2.0, 0.6, 0.2))
    models[SCREEN].append(m)
    scene.cube_buffers(SCREEN)

    # SHOP_BLOOR
    m = IDENTITY
    m = translate(m, vec3(100.0 - 3350.0, -280.0 + 2600.0, -2000.0 + 11450.0))
    m = scale(m, vec3(15.0, 9.8, 0.05))
    models[SHOP_BLOOR].append(m)
    m = IDENTITY
    m = translate(m, vec3(-3450.0 - 3350.0, -280.0 + 2600.0, -2000.0 + 11450.0))
    m = scale(m, vec3(15.0, 9.8, 0.05))
    models[SHOP_BLOOR].append(m)
    m = IDENTITY
    m = translate(m, vec3(-1670.0 - 3350.0, 150.0 + 2600.0, -2000.0 + 11450.0))
    m = scale(m, vec3(15.6, 2.8, 0.05))
    models[SHOP_BLOOR].append(m)

    scene.cube_buffers(SHOP_BLOOR)

    # SMALL_ROOF:
    cubes[SMALL_ROOF] = cubesphere(100.0, 1, False)
    m = IDENTITY
    m = translate(m, vec3(-1600.0 - 3350.0, 20.0 + 2600.0, -300.0 + 11450.0))
    m = scale(m, vec3(40.0, 0.4, 0.5))
    models[SMALL_ROOF].append(m)
    m = translate(m, vec3(0.0, -700.0, 0.0))
    models[SMALL_ROOF].append(m)
    m = translate(m, vec3(0.0, -700.0, 0.0))
    models[SMALL_ROOF].append(m)
    # LEFT SMALL_ROOF:
    m = IDENTITY
    m = translate(m, vec3(950.0 - 3350.0, 20.0 + 2600.0, -1000.0 + 11450.0))
    m = rotate(m, radians(90.0), Y)
    m = scale(m, vec3(10.0, 0.4, 0.5))
    models[SMALL_ROOF].append(m)
    m = translate(m, vec3(0.0, -700.0, 0.0))
    models[SMALL_ROOF].append(m)
    m = translate(m, vec3(0.0, -700.0, 0.0))
    models[SMALL_ROOF].append(m)

    # RIGHT:
    m = IDENTITY
    m = translate(m, vec3(-4300.0 - 3350.0, 20.0 + 2600.0, -1000.0 + 11450.0))
    m = rotate(m, radians(90.0), Y)
    m = scale(m, vec3(10.0, 0.4, 0.5))
    models[SMALL_ROOF].append(m)
    m = translate(m, vec3(0.0, -700.0, 0.0))
    models[SMALL_ROOF].append(m)
    m = translate(m, vec3(0.0, -700.0, 0.0))
    models[SMALL_ROOF].append(m)
    scene.cube_buffers(SMALL_ROOF)

    # SHOE1 SHOE2 SHOE3
    m = IDENTITY
    m = translate(m, vec3(600.0 - 3350.0, 130.0 + 2600.0, -300.0 + 11450.0))
    m = scale(m, vec3(200.0, 200.0, 100.0))
    models[SHOE1].append(m)
    cur = translate(m, vec3(-2.0, 0.0, 0.0))
    models[SHOE2].append(cur)
    for _ in range(0, 5):
        m = translate(m, vec3(-4.0, 0.0, 0.0))
        models[SHOE1].append(m)
        cur = translate(cur, vec3(-4.0, 0.0, 0.0))
        models[SHOE2].append(cur)
    m = IDENTITY
    m = translate(m, vec3(600.0 - 3350.0, -150.0 + 2600.0, -300.0 + 11450.0))
    m = scale(m, vec3(200.0, 200.0, 100.0))
    cur = translate(m, vec3(-2.0, 0.0, 0.0))
    models[SHOE2].append(cur)
    models[SHOE3].append(m)
    for _ in range(0, 5):
        cur = translate(cur, vec3(-4.0, 0.0, 0.0))
        models[SHOE2].append(cur)
        m = translate(m, vec3(-4.0, 0.0, 0.0))
        models[SHOE3].append(m)
    m = IDENTITY
    m = translate(m, vec3(600.0 - 3350.0, -430.0 + 2600.0, -300.0 + 11450.0))
    m = scale(m, vec3(200.0, 200.0, 100.0))
    cur = translate(m, vec3(-2.0, 0.0, 0.0))
    models[SHOE1].append(cur)
    models[SHOE3].append(m)
    for _ in range(0, 5):
        m = translate(m, vec3(-4.0, 0.0, 0.0))
        models[SHOE3].append(m)
        cur = translate(cur, vec3(-4.0, 0.0, 0.0))
        models[SHOE1].append(cur)

    scene.square_buffers(SHOE1)
    scene.square_buffers(SHOE2)
    scene.square_buffers(SHOE3)

    # ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
