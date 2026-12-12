"""Scene area: tech store (converted from Scene.cpp by tools/port_scene.py)."""

from __future__ import annotations

from pyglm.glm import radians, rotate, scale, translate, vec3

from ..geometry import cubesphere, cylinder, torus
from .builder import SceneBuilder
from .common import IDENTITY, X, Y, Z
from .names import (
    CASHIER6,
    CIRCLE_LIGHT7,
    COLUMN,
    FRIDGE1,
    FRIDGE2,
    FRIDGE_BODY,
    INSIDE_ROOF,
    MICRO,
    OVEN,
    ROOF_WALL,
    SCREEN,
    SHOP_BLOOR,
    STOVE,
    SYRIA,
    TECH_GROUND,
    TECH_STORE,
    TV,
    WASHING1,
    WASHING2,
    WASHING_BODY,
)


def build(scene: SceneBuilder) -> None:
    cubes, cylinders, toruses, models = scene.cubes, scene.cylinders, scene.toruses, scene.models
    # ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    # TECH_STORE::::::::::::::::::::::::::::::::
    # GROUND FLOOR:
    cubes[TECH_STORE] = cubesphere(500.0, 1, False)
    m = IDENTITY
    m = translate(m, vec3(-13460.0, -300.0, 2850.0))
    m = scale(m, vec3(3.5, 2.1, 16.9))
    models[TECH_STORE].append(m)
    cubes[TECH_STORE] = cubes[TECH_STORE].reversed()
    scene.cube_buffers(TECH_STORE)

    # TECH_GROUND
    cubes[TECH_GROUND] = cubesphere(500.0, 1, False)
    m = IDENTITY
    m = translate(m, vec3(-13460.0, -900.0, 2850.0))
    m = scale(m, vec3(3.5, 0.005, 16.9))
    models[TECH_GROUND].append(m)
    cubes[TECH_GROUND] = cubes[TECH_GROUND].reversed()
    scene.cube_buffers(TECH_GROUND)

    # CIRCLE_LIGHT7:
    cylinders[CIRCLE_LIGHT7] = cylinder(60.0, 60.0, 10.0, 36, 1, True, 2)
    m = IDENTITY
    m = translate(m, vec3(-13460.0, 230.0, 300.0))
    m = scale(m, vec3(3.0, 3.0, 3.0))
    models[CIRCLE_LIGHT7].append(m)
    for _ in range(0, 3):
        m = translate(m, vec3(0.0, 0.0, 700.0))
        models[CIRCLE_LIGHT7].append(m)
    scene.cylinder_buffers(CIRCLE_LIGHT7)

    # WASHINGs:
    cubes[WASHING_BODY] = cubesphere(350.0, 1, True)
    m = IDENTITY
    m = translate(m, vec3(-12800.0, -700.0, -800.0))
    m = scale(m, vec3(1.0, 1.0, 0.9))
    models[WASHING_BODY].append(m)
    cur = m
    m = translate(m, vec3(0.0, 0.0, 1300.0))
    models[WASHING_BODY].append(m)
    m = translate(m, vec3(-1400.0, 0.0, 0.0))
    models[WASHING_BODY].append(m)
    m = translate(cur, vec3(-1400.0, 0.0, 0.0))
    models[WASHING_BODY].append(m)

    # for Oven:
    cur = m
    m = translate(m, vec3(0.0, 0.0, 2400.0))
    models[WASHING_BODY].append(m)

    m = translate(m, vec3(0.0, 0.0, 800.0))
    models[WASHING_BODY].append(m)

    m = translate(m, vec3(0.0, 0.0, 800.0))
    models[WASHING_BODY].append(m)

    # for micro:
    m = translate(cur, vec3(0.0, 290.0, 2400.0))
    m = scale(m, vec3(0.5, 0.4, 0.8))
    models[WASHING_BODY].append(m)

    m = translate(m, vec3(0.0, 0.0, 980.0))
    models[WASHING_BODY].append(m)

    m = translate(m, vec3(0.0, 0.0, 980.0))
    models[WASHING_BODY].append(m)

    scene.cube_buffers(WASHING_BODY)
    scene.cube_buffers(WASHING_BODY)

    # WASHING1:
    cubes[WASHING1] = cubesphere(350.0, 1, True)
    cubes[WASHING2] = cubesphere(350.0, 1, True)
    m = IDENTITY
    m = translate(m, vec3(-12800.0, -700.0, -800.0))
    m = scale(m, vec3(1.0, 1.0, 0.9))
    models[WASHING1].append(m)
    cur = m
    m = translate(m, vec3(0.0, 0.0, 1300.0))
    models[WASHING1].append(m)
    m = translate(m, vec3(-1400.0, 0.0, 0.0))
    models[WASHING2].append(m)
    m = translate(cur, vec3(-1400.0, 0.0, 0.0))
    models[WASHING2].append(m)

    scene.cube_buffers(WASHING1)
    scene.cube_buffers(WASHING2)

    # OVEN:
    cubes[OVEN] = cubesphere(350.0, 1, True)
    m = IDENTITY
    m = translate(m, vec3(-12800.0 - 1400.0, -765.0, 1365.0))
    m = scale(m, vec3(1.0, 1.55, 2.05))
    models[OVEN].append(m)
    m = IDENTITY
    m = translate(m, vec3(-12800.0 - 1400.0, -765.0, 2080.0))
    m = scale(m, vec3(1.0, 1.55, 2.05))
    models[OVEN].append(m)
    m = IDENTITY
    m = translate(m, vec3(-12800.0 - 1400.0, -765.0, 2800.0))
    m = scale(m, vec3(1.0, 1.55, 2.05))
    models[OVEN].append(m)
    scene.cube_buffers(OVEN)

    # MICRO:
    cubes[MICRO] = cubesphere(350.0, 1, True)
    m = IDENTITY
    m = translate(m, vec3(-12800.0 - 1505.0, -405.0, 1355.0))
    m = scale(m, vec3(1.0, 0.48, 0.74))
    models[MICRO].append(m)
    m = IDENTITY
    m = translate(m, vec3(-12800.0 - 1505.0, -405.0, 2060.0))
    m = scale(m, vec3(1.0, 0.48, 0.75))
    models[MICRO].append(m)
    m = IDENTITY
    m = translate(m, vec3(-12800.0 - 1505.0, -405.0, 2765.0))
    m = scale(m, vec3(1.0, 0.48, 0.75))
    models[MICRO].append(m)
    scene.cube_buffers(MICRO)

    # FRIDGEs:
    cubes[FRIDGE_BODY] = cubesphere(400.0, 1, True)
    m = IDENTITY
    m = translate(m, vec3(-12800.0, -430.0, 5800.0))
    m = scale(m, vec3(1.0, 2.0, 0.9))
    models[FRIDGE_BODY].append(m)
    cur = m
    m = translate(m, vec3(0.0, 0.0, 1300.0))
    models[FRIDGE_BODY].append(m)
    m = translate(m, vec3(-1400.0, 0.0, 0.0))
    m = scale(m, vec3(1.0, 1.0, 1.7))
    models[FRIDGE_BODY].append(m)
    m = translate(cur, vec3(-1400.0, 0.0, 0.0))
    m = scale(m, vec3(1.0, 1.0, 1.7))
    models[FRIDGE_BODY].append(m)

    scene.cube_buffers(FRIDGE_BODY)

    # FRIDGE1:
    cubes[FRIDGE1] = cubesphere(400.0, 1, True)
    cubes[FRIDGE2] = cubesphere(400.0, 1, True)
    m = IDENTITY
    m = translate(m, vec3(-12800.0, -430.0, 5800.0))
    m = scale(m, vec3(1.0, 2.1, 2.0))
    models[FRIDGE2].append(m)
    cur = m
    m = translate(m, vec3(0.0, 0.0, 580.0))
    models[FRIDGE2].append(m)
    m = translate(m, vec3(-1400.0, 0.0, 0.0))
    m = scale(m, vec3(1.0, 1.04, 1.03))
    models[FRIDGE1].append(m)
    m = translate(cur, vec3(-1400.0, 0.0, 0.0))
    m = scale(m, vec3(1.0, 1.04, 1.03))
    models[FRIDGE1].append(m)

    scene.cube_buffers(FRIDGE1)
    scene.cube_buffers(FRIDGE2)

    # STOVE:
    scene.load_model(STOVE, "stove")
    m = IDENTITY
    m = translate(m, vec3(-12800.0 - 1400.0, -900.0, 4800.0))
    m = rotate(m, radians(-90.0), X)
    m = rotate(m, radians(-90.0), Z)
    m = scale(m, vec3(600.0, 450.0, 400.0))
    models[STOVE].append(m)
    m = IDENTITY
    m = translate(m, vec3(-12800.0 - 1400.0, -900.0, 4200.0))
    m = rotate(m, radians(-90.0), X)
    m = rotate(m, radians(-90.0), Z)
    m = scale(m, vec3(600.0, 450.0, 400.0))
    models[STOVE].append(m)
    m = IDENTITY
    m = translate(m, vec3(-12800.0 - 1400.0, -900.0, 3600.0))
    m = rotate(m, radians(-90.0), X)
    m = rotate(m, radians(-90.0), Z)
    m = scale(m, vec3(600.0, 450.0, 400.0))
    models[STOVE].append(m)
    scene.model_buffers(STOVE)

    cubes[TV] = cubesphere(700.0, 1, False)
    m = IDENTITY
    m = translate(m, vec3(-12800.0 - 2055.0, 0.0, 4800.0))
    models[TV].append(m)
    m = translate(m, vec3(0.0, 0.0, -1000.0))
    models[TV].append(m)
    m = translate(m, vec3(0.0, 0.0, -1000.0))
    models[TV].append(m)
    m = translate(m, vec3(0.0, 0.0, -1000.0))
    models[TV].append(m)
    m = translate(m, vec3(0.0, 0.0, -1000.0))
    models[TV].append(m)
    m = translate(m, vec3(0.0, 0.0, -1000.0))
    models[TV].append(m)
    m = translate(m, vec3(0.0, 0.0, -1000.0))
    models[TV].append(m)
    scene.cube_buffers(TV)

    cubes[SYRIA] = cubesphere(700.0, 1, False)
    m = IDENTITY
    m = translate(m, vec3(-12800.0 - 2050.0, 5.0, 4800.0))
    m = scale(m, vec3(1.0, 0.5, 0.5))
    models[SYRIA].append(m)
    m = translate(m, vec3(0.0, 0.0, -2000.0))
    models[SYRIA].append(m)
    m = translate(m, vec3(0.0, 0.0, -2000.0))
    models[SYRIA].append(m)
    m = translate(m, vec3(0.0, 0.0, -2000.0))
    models[SYRIA].append(m)
    m = translate(m, vec3(0.0, 0.0, -2000.0))
    models[SYRIA].append(m)
    m = translate(m, vec3(0.0, 0.0, -2000.0))
    models[SYRIA].append(m)
    m = translate(m, vec3(0.0, 0.0, -2000.0))
    models[SYRIA].append(m)
    scene.cube_buffers(SYRIA)

    m = IDENTITY
    m = translate(m, vec3(-13795.0, -750.0, -1570.0))
    m = rotate(m, radians(90.0), Y)
    m = scale(m, vec3(1.0, 1.2, 4.0))
    models[CASHIER6].append(m)
    scene.cube_buffers(CASHIER6)

    # SCREEN:
    m = IDENTITY
    m = translate(m, vec3(-13795.0, -520.0, -1570.0))
    m = rotate(m, radians(90.0), Y)
    m = scale(m, vec3(0.1, 1.6, 2.8))
    models[SCREEN].append(m)
    m = translate(m, vec3(0.0, -35.0, 0.0))
    m = scale(m, vec3(2.0, 0.6, 0.2))
    models[SCREEN].append(m)
    scene.cube_buffers(SCREEN)

    # SHOP_BLOOR
    m = IDENTITY
    m = translate(m, vec3(-12430.0, -280.0, -400.0))
    m = rotate(m, radians(90.0), Y)
    m = scale(m, vec3(28.0, 9.8, 0.05))
    models[SHOP_BLOOR].append(m)
    m = IDENTITY
    m = translate(m, vec3(-12430.0, 45.0, 2280.0))
    m = rotate(m, radians(90.0), Y)
    m = scale(m, vec3(18.1, 4.3, 0.05))
    models[SHOP_BLOOR].append(m)
    m = IDENTITY
    m = translate(m, vec3(-12430.0, -280.0, 5550.0))
    m = rotate(m, radians(90.0), Y)
    m = scale(m, vec3(38.0, 9.8, 0.05))
    models[SHOP_BLOOR].append(m)

    scene.cube_buffers(SHOP_BLOOR)
    # --------------------------------------------------------------------------------------------------

    # FIRST FLOOR:
    m = IDENTITY
    m = translate(m, vec3(-13460.0, -300.0 + 1300.0, 2850.0))
    m = scale(m, vec3(3.5, 2.1, 16.9))
    models[TECH_STORE].append(m)
    cubes[TECH_STORE] = cubes[TECH_STORE].reversed()
    scene.cube_buffers(TECH_STORE)

    # TECH_GROUND
    m = IDENTITY
    m = translate(m, vec3(-13460.0, -900.0 + 1300.0, 2850.0))
    m = scale(m, vec3(3.5, 0.005, 16.9))
    models[TECH_GROUND].append(m)
    cubes[TECH_GROUND] = cubes[TECH_GROUND].reversed()
    scene.cube_buffers(TECH_GROUND)

    # CIRCLE_LIGHT7:
    m = IDENTITY
    m = translate(m, vec3(-13460.0, 230.0 + 1300.0, 300.0))
    m = scale(m, vec3(3.0, 3.0, 3.0))
    models[CIRCLE_LIGHT7].append(m)
    for _ in range(0, 3):
        m = translate(m, vec3(0.0, 0.0, 700.0))
        models[CIRCLE_LIGHT7].append(m)
    scene.cylinder_buffers(CIRCLE_LIGHT7)

    # WASHINGs:
    m = IDENTITY
    m = translate(m, vec3(-12800.0, -700.0 + 1300.0, -800.0))
    m = scale(m, vec3(1.0, 1.0, 0.9))
    models[WASHING_BODY].append(m)
    cur = m
    m = translate(m, vec3(0.0, 0.0, 1300.0))
    models[WASHING_BODY].append(m)
    m = translate(m, vec3(-1400.0, 0.0, 0.0))
    models[WASHING_BODY].append(m)
    m = translate(cur, vec3(-1400.0, 0.0, 0.0))
    models[WASHING_BODY].append(m)

    # for Oven:
    cur = m
    m = translate(m, vec3(0.0, 0.0, 2400.0))
    models[WASHING_BODY].append(m)

    m = translate(m, vec3(0.0, 0.0, 800.0))
    models[WASHING_BODY].append(m)

    m = translate(m, vec3(0.0, 0.0, 800.0))
    models[WASHING_BODY].append(m)

    # for micro:
    m = translate(cur, vec3(0.0, 290.0, 2400.0))
    m = scale(m, vec3(0.5, 0.4, 0.8))
    models[WASHING_BODY].append(m)

    m = translate(m, vec3(0.0, 0.0, 980.0))
    models[WASHING_BODY].append(m)

    m = translate(m, vec3(0.0, 0.0, 980.0))
    models[WASHING_BODY].append(m)

    scene.cube_buffers(WASHING_BODY)
    scene.cube_buffers(WASHING_BODY)

    # WASHING1:
    m = IDENTITY
    m = translate(m, vec3(-12800.0, -700.0 + 1300.0, -800.0))
    m = scale(m, vec3(1.0, 1.0, 0.9))
    models[WASHING1].append(m)
    cur = m
    m = translate(m, vec3(0.0, 0.0, 1300.0))
    models[WASHING1].append(m)
    m = translate(m, vec3(-1400.0, 0.0, 0.0))
    models[WASHING2].append(m)
    m = translate(cur, vec3(-1400.0, 0.0, 0.0))
    models[WASHING2].append(m)

    scene.cube_buffers(WASHING1)
    scene.cube_buffers(WASHING2)

    # OVEN:
    m = IDENTITY
    m = translate(m, vec3(-12800.0 - 1400.0, -765.0 + 1300.0, 1365.0))
    m = scale(m, vec3(1.0, 1.55, 2.05))
    models[OVEN].append(m)
    m = IDENTITY
    m = translate(m, vec3(-12800.0 - 1400.0, -765.0 + 1300.0, 2080.0))
    m = scale(m, vec3(1.0, 1.55, 2.05))
    models[OVEN].append(m)
    m = IDENTITY
    m = translate(m, vec3(-12800.0 - 1400.0, -765.0 + 1300.0, 2800.0))
    m = scale(m, vec3(1.0, 1.55, 2.05))
    models[OVEN].append(m)
    scene.cube_buffers(OVEN)

    # MICRO:
    m = IDENTITY
    m = translate(m, vec3(-12800.0 - 1505.0, -405.0 + 1300.0, 1355.0))
    m = scale(m, vec3(1.0, 0.48, 0.74))
    models[MICRO].append(m)
    m = IDENTITY
    m = translate(m, vec3(-12800.0 - 1505.0, -405.0 + 1300.0, 2060.0))
    m = scale(m, vec3(1.0, 0.48, 0.75))
    models[MICRO].append(m)
    m = IDENTITY
    m = translate(m, vec3(-12800.0 - 1505.0, -405.0 + 1300.0, 2765.0))
    m = scale(m, vec3(1.0, 0.48, 0.75))
    models[MICRO].append(m)
    scene.cube_buffers(MICRO)

    # FRIDGEs:
    m = IDENTITY
    m = translate(m, vec3(-12800.0, -430.0 + 1300.0, 5800.0))
    m = scale(m, vec3(1.0, 2.0, 0.9))
    models[FRIDGE_BODY].append(m)
    cur = m
    m = translate(m, vec3(0.0, 0.0, 1300.0))
    models[FRIDGE_BODY].append(m)
    m = translate(m, vec3(-1400.0, 0.0, 0.0))
    m = scale(m, vec3(1.0, 1.0, 1.7))
    models[FRIDGE_BODY].append(m)
    m = translate(cur, vec3(-1400.0, 0.0, 0.0))
    m = scale(m, vec3(1.0, 1.0, 1.7))
    models[FRIDGE_BODY].append(m)

    scene.cube_buffers(FRIDGE_BODY)

    # FRIDGE1:
    m = IDENTITY
    m = translate(m, vec3(-12800.0, -430.0 + 1300.0, 5800.0))
    m = scale(m, vec3(1.0, 2.1, 2.0))
    models[FRIDGE2].append(m)
    cur = m
    m = translate(m, vec3(0.0, 0.0, 580.0))
    models[FRIDGE2].append(m)
    m = translate(m, vec3(-1400.0, 0.0, 0.0))
    m = scale(m, vec3(1.0, 1.04, 1.03))
    models[FRIDGE1].append(m)
    m = translate(cur, vec3(-1400.0, 0.0, 0.0))
    m = scale(m, vec3(1.0, 1.04, 1.03))
    models[FRIDGE1].append(m)

    scene.cube_buffers(FRIDGE1)
    scene.cube_buffers(FRIDGE2)

    # STOVE:
    m = IDENTITY
    m = translate(m, vec3(-12800.0 - 1400.0, -900.0 + 1300.0, 4800.0))
    m = rotate(m, radians(-90.0), X)
    m = rotate(m, radians(-90.0), Z)
    m = scale(m, vec3(600.0, 450.0, 400.0))
    models[STOVE].append(m)
    m = IDENTITY
    m = translate(m, vec3(-12800.0 - 1400.0, -900.0 + 1300.0, 4200.0))
    m = rotate(m, radians(-90.0), X)
    m = rotate(m, radians(-90.0), Z)
    m = scale(m, vec3(600.0, 450.0, 400.0))
    models[STOVE].append(m)
    m = IDENTITY
    m = translate(m, vec3(-12800.0 - 1400.0, -900.0 + 1300.0, 3600.0))
    m = rotate(m, radians(-90.0), X)
    m = rotate(m, radians(-90.0), Z)
    m = scale(m, vec3(600.0, 450.0, 400.0))
    models[STOVE].append(m)
    scene.model_buffers(STOVE)

    m = IDENTITY
    m = translate(m, vec3(-12800.0 - 2055.0, 0.0 + 1300.0, 4800.0))
    models[TV].append(m)
    m = translate(m, vec3(0.0, 0.0, -1000.0))
    models[TV].append(m)
    m = translate(m, vec3(0.0, 0.0, -1000.0))
    models[TV].append(m)
    m = translate(m, vec3(0.0, 0.0, -1000.0))
    models[TV].append(m)
    m = translate(m, vec3(0.0, 0.0, -1000.0))
    models[TV].append(m)
    m = translate(m, vec3(0.0, 0.0, -1000.0))
    models[TV].append(m)
    m = translate(m, vec3(0.0, 0.0, -1000.0))
    models[TV].append(m)
    scene.cube_buffers(TV)

    m = IDENTITY
    m = translate(m, vec3(-12800.0 - 2050.0, 5.0 + 1300.0, 4800.0))
    m = scale(m, vec3(1.0, 0.5, 0.5))
    models[SYRIA].append(m)
    m = translate(m, vec3(0.0, 0.0, -2000.0))
    models[SYRIA].append(m)
    m = translate(m, vec3(0.0, 0.0, -2000.0))
    models[SYRIA].append(m)
    m = translate(m, vec3(0.0, 0.0, -2000.0))
    models[SYRIA].append(m)
    m = translate(m, vec3(0.0, 0.0, -2000.0))
    models[SYRIA].append(m)
    m = translate(m, vec3(0.0, 0.0, -2000.0))
    models[SYRIA].append(m)
    m = translate(m, vec3(0.0, 0.0, -2000.0))
    models[SYRIA].append(m)
    scene.cube_buffers(SYRIA)

    m = IDENTITY
    m = translate(m, vec3(-13795.0, -750.0 + 1300.0, -1570.0))
    m = rotate(m, radians(90.0), Y)
    m = scale(m, vec3(1.0, 1.2, 4.0))
    models[CASHIER6].append(m)
    scene.cube_buffers(CASHIER6)

    # SCREEN:
    m = IDENTITY
    m = translate(m, vec3(-13795.0, -520.0 + 1300.0, -1570.0))
    m = rotate(m, radians(90.0), Y)
    m = scale(m, vec3(0.1, 1.6, 2.8))
    models[SCREEN].append(m)
    m = translate(m, vec3(0.0, -35.0, 0.0))
    m = scale(m, vec3(2.0, 0.6, 0.2))
    models[SCREEN].append(m)
    scene.cube_buffers(SCREEN)

    # SHOP_BLOOR
    m = IDENTITY
    m = translate(m, vec3(-12430.0, -280.0 + 1300.0, -400.0))
    m = rotate(m, radians(90.0), Y)
    m = scale(m, vec3(28.0, 9.8, 0.05))
    models[SHOP_BLOOR].append(m)
    m = IDENTITY
    m = translate(m, vec3(-12430.0, 45.0 + 1300.0, 2280.0))
    m = rotate(m, radians(90.0), Y)
    m = scale(m, vec3(18.1, 4.3, 0.05))
    models[SHOP_BLOOR].append(m)
    m = IDENTITY
    m = translate(m, vec3(-12430.0, -280.0 + 1300.0, 5550.0))
    m = rotate(m, radians(90.0), Y)
    m = scale(m, vec3(38.0, 9.8, 0.05))
    models[SHOP_BLOOR].append(m)

    scene.cube_buffers(SHOP_BLOOR)
    # --------------------------------------------------------------------------------------------------

    # FIRST FLOOR:
    m = IDENTITY
    m = translate(m, vec3(-13460.0, -300.0 + 2600.0, 2850.0))
    m = scale(m, vec3(3.5, 2.1, 16.9))
    models[TECH_STORE].append(m)
    cubes[TECH_STORE] = cubes[TECH_STORE].reversed()
    scene.cube_buffers(TECH_STORE)

    # TECH_GROUND
    m = IDENTITY
    m = translate(m, vec3(-13460.0, -900.0 + 2600.0, 2850.0))
    m = scale(m, vec3(3.5, 0.005, 16.9))
    models[TECH_GROUND].append(m)
    cubes[TECH_GROUND] = cubes[TECH_GROUND].reversed()
    scene.cube_buffers(TECH_GROUND)

    # CIRCLE_LIGHT7:
    m = IDENTITY
    m = translate(m, vec3(-13460.0, 230.0 + 2600.0, 300.0))
    m = scale(m, vec3(3.0, 3.0, 3.0))
    models[CIRCLE_LIGHT7].append(m)
    for _ in range(0, 3):
        m = translate(m, vec3(0.0, 0.0, 700.0))
        models[CIRCLE_LIGHT7].append(m)
    scene.cylinder_buffers(CIRCLE_LIGHT7)

    # WASHINGs:
    m = IDENTITY
    m = translate(m, vec3(-12800.0, -700.0 + 2600.0, -800.0))
    m = scale(m, vec3(1.0, 1.0, 0.9))
    models[WASHING_BODY].append(m)
    cur = m
    m = translate(m, vec3(0.0, 0.0, 1300.0))
    models[WASHING_BODY].append(m)
    m = translate(m, vec3(-1400.0, 0.0, 0.0))
    models[WASHING_BODY].append(m)
    m = translate(cur, vec3(-1400.0, 0.0, 0.0))
    models[WASHING_BODY].append(m)

    # for Oven:
    cur = m
    m = translate(m, vec3(0.0, 0.0, 2400.0))
    models[WASHING_BODY].append(m)

    m = translate(m, vec3(0.0, 0.0, 800.0))
    models[WASHING_BODY].append(m)

    m = translate(m, vec3(0.0, 0.0, 800.0))
    models[WASHING_BODY].append(m)

    # for micro:
    m = translate(cur, vec3(0.0, 290.0, 2400.0))
    m = scale(m, vec3(0.5, 0.4, 0.8))
    models[WASHING_BODY].append(m)

    m = translate(m, vec3(0.0, 0.0, 980.0))
    models[WASHING_BODY].append(m)

    m = translate(m, vec3(0.0, 0.0, 980.0))
    models[WASHING_BODY].append(m)

    scene.cube_buffers(WASHING_BODY)
    scene.cube_buffers(WASHING_BODY)

    # WASHING1:
    m = IDENTITY
    m = translate(m, vec3(-12800.0, -700.0 + 2600.0, -800.0))
    m = scale(m, vec3(1.0, 1.0, 0.9))
    models[WASHING1].append(m)
    cur = m
    m = translate(m, vec3(0.0, 0.0, 1300.0))
    models[WASHING1].append(m)
    m = translate(m, vec3(-1400.0, 0.0, 0.0))
    models[WASHING2].append(m)
    m = translate(cur, vec3(-1400.0, 0.0, 0.0))
    models[WASHING2].append(m)

    scene.cube_buffers(WASHING1)
    scene.cube_buffers(WASHING2)

    # OVEN:
    m = IDENTITY
    m = translate(m, vec3(-12800.0 - 1400.0, -765.0 + 2600.0, 1365.0))
    m = scale(m, vec3(1.0, 1.55, 2.05))
    models[OVEN].append(m)
    m = IDENTITY
    m = translate(m, vec3(-12800.0 - 1400.0, -765.0 + 2600.0, 2080.0))
    m = scale(m, vec3(1.0, 1.55, 2.05))
    models[OVEN].append(m)
    m = IDENTITY
    m = translate(m, vec3(-12800.0 - 1400.0, -765.0 + 2600.0, 2800.0))
    m = scale(m, vec3(1.0, 1.55, 2.05))
    models[OVEN].append(m)
    scene.cube_buffers(OVEN)

    # MICRO:
    m = IDENTITY
    m = translate(m, vec3(-12800.0 - 1505.0, -405.0 + 2600.0, 1355.0))
    m = scale(m, vec3(1.0, 0.48, 0.74))
    models[MICRO].append(m)
    m = IDENTITY
    m = translate(m, vec3(-12800.0 - 1505.0, -405.0 + 2600.0, 2060.0))
    m = scale(m, vec3(1.0, 0.48, 0.75))
    models[MICRO].append(m)
    m = IDENTITY
    m = translate(m, vec3(-12800.0 - 1505.0, -405.0 + 2600.0, 2765.0))
    m = scale(m, vec3(1.0, 0.48, 0.75))
    models[MICRO].append(m)
    scene.cube_buffers(MICRO)

    # FRIDGEs:
    m = IDENTITY
    m = translate(m, vec3(-12800.0, -430.0 + 2600.0, 5800.0))
    m = scale(m, vec3(1.0, 2.0, 0.9))
    models[FRIDGE_BODY].append(m)
    cur = m
    m = translate(m, vec3(0.0, 0.0, 1300.0))
    models[FRIDGE_BODY].append(m)
    m = translate(m, vec3(-1400.0, 0.0, 0.0))
    m = scale(m, vec3(1.0, 1.0, 1.7))
    models[FRIDGE_BODY].append(m)
    m = translate(cur, vec3(-1400.0, 0.0, 0.0))
    m = scale(m, vec3(1.0, 1.0, 1.7))
    models[FRIDGE_BODY].append(m)

    scene.cube_buffers(FRIDGE_BODY)

    # FRIDGE1:
    m = IDENTITY
    m = translate(m, vec3(-12800.0, -430.0 + 2600.0, 5800.0))
    m = scale(m, vec3(1.0, 2.1, 2.0))
    models[FRIDGE2].append(m)
    cur = m
    m = translate(m, vec3(0.0, 0.0, 580.0))
    models[FRIDGE2].append(m)
    m = translate(m, vec3(-1400.0, 0.0, 0.0))
    m = scale(m, vec3(1.0, 1.04, 1.03))
    models[FRIDGE1].append(m)
    m = translate(cur, vec3(-1400.0, 0.0, 0.0))
    m = scale(m, vec3(1.0, 1.04, 1.03))
    models[FRIDGE1].append(m)

    scene.cube_buffers(FRIDGE1)
    scene.cube_buffers(FRIDGE2)

    # STOVE:
    m = IDENTITY
    m = translate(m, vec3(-12800.0 - 1400.0, -900.0 + 2600.0, 4800.0))
    m = rotate(m, radians(-90.0), X)
    m = rotate(m, radians(-90.0), Z)
    m = scale(m, vec3(600.0, 450.0, 400.0))
    models[STOVE].append(m)
    m = IDENTITY
    m = translate(m, vec3(-12800.0 - 1400.0, -900.0 + 2600.0, 4200.0))
    m = rotate(m, radians(-90.0), X)
    m = rotate(m, radians(-90.0), Z)
    m = scale(m, vec3(600.0, 450.0, 400.0))
    models[STOVE].append(m)
    m = IDENTITY
    m = translate(m, vec3(-12800.0 - 1400.0, -900.0 + 2600.0, 3600.0))
    m = rotate(m, radians(-90.0), X)
    m = rotate(m, radians(-90.0), Z)
    m = scale(m, vec3(600.0, 450.0, 400.0))
    models[STOVE].append(m)
    scene.model_buffers(STOVE)

    m = IDENTITY
    m = translate(m, vec3(-12800.0 - 2055.0, 0.0 + 2600.0, 4800.0))
    models[TV].append(m)
    m = translate(m, vec3(0.0, 0.0, -1000.0))
    models[TV].append(m)
    m = translate(m, vec3(0.0, 0.0, -1000.0))
    models[TV].append(m)
    m = translate(m, vec3(0.0, 0.0, -1000.0))
    models[TV].append(m)
    m = translate(m, vec3(0.0, 0.0, -1000.0))
    models[TV].append(m)
    m = translate(m, vec3(0.0, 0.0, -1000.0))
    models[TV].append(m)
    m = translate(m, vec3(0.0, 0.0, -1000.0))
    models[TV].append(m)
    scene.cube_buffers(TV)

    m = IDENTITY
    m = translate(m, vec3(-12800.0 - 2050.0, 5.0 + 2600.0, 4800.0))
    m = scale(m, vec3(1.0, 0.5, 0.5))
    models[SYRIA].append(m)
    m = translate(m, vec3(0.0, 0.0, -2000.0))
    models[SYRIA].append(m)
    m = translate(m, vec3(0.0, 0.0, -2000.0))
    models[SYRIA].append(m)
    m = translate(m, vec3(0.0, 0.0, -2000.0))
    models[SYRIA].append(m)
    m = translate(m, vec3(0.0, 0.0, -2000.0))
    models[SYRIA].append(m)
    m = translate(m, vec3(0.0, 0.0, -2000.0))
    models[SYRIA].append(m)
    m = translate(m, vec3(0.0, 0.0, -2000.0))
    models[SYRIA].append(m)
    scene.cube_buffers(SYRIA)

    m = IDENTITY
    m = translate(m, vec3(-13795.0, -750.0 + 2600.0, -1570.0))
    m = rotate(m, radians(90.0), Y)
    m = scale(m, vec3(1.0, 1.2, 4.0))
    models[CASHIER6].append(m)
    scene.cube_buffers(CASHIER6)

    # SCREEN:
    m = IDENTITY
    m = translate(m, vec3(-13795.0, -520.0 + 2600.0, -1570.0))
    m = rotate(m, radians(90.0), Y)
    m = scale(m, vec3(0.1, 1.6, 2.8))
    models[SCREEN].append(m)
    m = translate(m, vec3(0.0, -35.0, 0.0))
    m = scale(m, vec3(2.0, 0.6, 0.2))
    models[SCREEN].append(m)
    scene.cube_buffers(SCREEN)

    # SHOP_BLOOR
    m = IDENTITY
    m = translate(m, vec3(-12430.0, -280.0 + 2600.0, -400.0))
    m = rotate(m, radians(90.0), Y)
    m = scale(m, vec3(28.0, 9.8, 0.05))
    models[SHOP_BLOOR].append(m)
    m = IDENTITY
    m = translate(m, vec3(-12430.0, 45.0 + 2600.0, 2280.0))
    m = rotate(m, radians(90.0), Y)
    m = scale(m, vec3(18.1, 4.3, 0.05))
    models[SHOP_BLOOR].append(m)
    m = IDENTITY
    m = translate(m, vec3(-12430.0, -280.0 + 2600.0, 5550.0))
    m = rotate(m, radians(90.0), Y)
    m = scale(m, vec3(38.0, 9.8, 0.05))
    models[SHOP_BLOOR].append(m)

    scene.cube_buffers(SHOP_BLOOR)
    # --------------------------------------------------------------------------------------------------

    # INSIDE_ROOF:
    toruses[INSIDE_ROOF] = torus(1.0, 0.2, 4, 50, False, 2)
    m = IDENTITY
    m = translate(m, vec3(-4750.0, 350.0, 3650.0))
    m = scale(m, vec3(2.15 * 4250.0, 100.0, 1.8 * 3800.0))
    m = rotate(m, radians(45.0), Y)
    models[INSIDE_ROOF].append(m)
    m = IDENTITY
    m = translate(m, vec3(-4750.0, 350.0 + 1300.0, 3650.0))
    m = scale(m, vec3(2.15 * 4250.0, 100.0, 1.8 * 3800.0))
    m = rotate(m, radians(45.0), Y)
    models[INSIDE_ROOF].append(m)
    scene.torus_buffers(INSIDE_ROOF)

    # first wall:::::::::::::::
    cubes[ROOF_WALL] = cubesphere(1000.0, 1, True)
    m = IDENTITY
    m = translate(m, vec3(-4750.0, 550.0, -250.0))
    m = scale(m, vec3(9.2, 0.33, 0.1))
    models[ROOF_WALL].append(m)

    m = IDENTITY
    m = translate(m, vec3(-4750.0, 550.0, 7550.0))
    m = scale(m, vec3(9.2, 0.33, 0.1))
    models[ROOF_WALL].append(m)

    m = IDENTITY
    m = translate(m, vec3(500.0, 550.0, 6000.0))
    m = rotate(m, radians(90.0), Y)
    m = scale(m, vec3(2.6, 0.33, 0.1))
    models[ROOF_WALL].append(m)
    m = IDENTITY
    m = translate(m, vec3(500.0, 550.0, 1140.0))
    m = rotate(m, radians(90.0), Y)
    m = scale(m, vec3(2.41, 0.33, 0.1))
    models[ROOF_WALL].append(m)

    m = IDENTITY
    m = translate(m, vec3(-9950.0, 550.0, 6000.0))
    m = rotate(m, radians(90.0), Y)
    m = scale(m, vec3(2.6, 0.33, 0.1))
    models[ROOF_WALL].append(m)
    m = IDENTITY
    m = translate(m, vec3(-9950.0, 550.0, 1140.0))
    m = rotate(m, radians(90.0), Y)
    m = scale(m, vec3(2.41, 0.33, 0.1))
    models[ROOF_WALL].append(m)
    scene.cube_buffers(ROOF_WALL)

    # second wall:::::::::::::::
    cubes[ROOF_WALL] = cubesphere(1000.0, 1, True)
    m = IDENTITY
    m = translate(m, vec3(-4750.0, 550.0 + 1300.0, -250.0))
    m = scale(m, vec3(9.2, 0.33, 0.1))
    models[ROOF_WALL].append(m)
    m = IDENTITY
    m = translate(m, vec3(-4750.0, 550.0 + 1300.0, 7550.0))
    m = scale(m, vec3(9.2, 0.33, 0.1))
    models[ROOF_WALL].append(m)
    m = IDENTITY
    m = translate(m, vec3(600.0, 550.0 + 1300.0, 3650.0))
    m = rotate(m, radians(90.0), Y)
    m = scale(m, vec3(6.65, 0.33, 0.1))
    models[ROOF_WALL].append(m)
    m = IDENTITY
    m = translate(m, vec3(-9950.0, 550.0 + 1300.0, 6000.0))
    m = rotate(m, radians(90.0), Y)
    m = scale(m, vec3(2.6, 0.33, 0.1))
    models[ROOF_WALL].append(m)
    m = IDENTITY
    m = translate(m, vec3(-9950.0, 550.0 + 1300.0, 1140.0))
    m = rotate(m, radians(90.0), Y)
    m = scale(m, vec3(2.41, 0.33, 0.1))
    models[ROOF_WALL].append(m)
    scene.cube_buffers(ROOF_WALL)

    # COLUMN:
    # LEFT:
    cylinders[COLUMN] = cylinder(250.0, 250.0, 3950.0, 36, 1, True, 2)
    m = IDENTITY
    m = translate(m, vec3(0.0, 1050.0, -300.0))
    models[COLUMN].append(m)
    m = translate(m, vec3(-1500.0, 0.0, 0.0))
    models[COLUMN].append(m)
    m = translate(m, vec3(-1500.0, 0.0, 0.0))
    models[COLUMN].append(m)
    m = translate(m, vec3(-3300.0, 0.0, 0.0))
    models[COLUMN].append(m)
    m = translate(m, vec3(-1500.0, 0.0, 0.0))
    models[COLUMN].append(m)
    m = translate(m, vec3(-1500.0, 0.0, 0.0))
    models[COLUMN].append(m)
    # RIGHT
    m = IDENTITY
    m = translate(m, vec3(0.0, 1050.0, 7500.0))
    models[COLUMN].append(m)
    m = translate(m, vec3(-1500.0, 0.0, 0.0))
    models[COLUMN].append(m)
    m = translate(m, vec3(-1500.0, 0.0, 0.0))
    models[COLUMN].append(m)
    m = translate(m, vec3(-3300.0, 0.0, 0.0))
    models[COLUMN].append(m)
    m = translate(m, vec3(-1500.0, 0.0, 0.0))
    models[COLUMN].append(m)
    m = translate(m, vec3(-1500.0, 0.0, 0.0))
    models[COLUMN].append(m)
    scene.cylinder_buffers(COLUMN)
