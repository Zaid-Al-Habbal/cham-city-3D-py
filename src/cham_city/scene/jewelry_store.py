"""Scene area: jewelry store (converted from Scene.cpp by tools/port_scene.py)."""

from __future__ import annotations

from pyglm.glm import radians, rotate, scale, translate, vec3

from ..geometry import cone, cubesphere, cylinder, torus
from .builder import SceneBuilder
from .common import IDENTITY, X, Y, frange
from .names import (
    CASHIER8,
    CIRCLE_LIGHT8,
    DISPLAY_BASE,
    DISPLAY_VIEW,
    JEW1,
    JEW2,
    JEW3,
    JEW4,
    JEW5,
    JEW6,
    JEW7,
    JEW8,
    JEW9,
    JEW10,
    JEW11,
    JEW12,
    JEW13,
    JEWELRY_GROUND,
    JEWELRY_STORE,
    SCREEN,
    SHOP_BLOOR,
    STONE,
    STONE2,
)


def build(scene: SceneBuilder) -> None:
    cubes, cylinders, cones, toruses, models = (
        scene.cubes,
        scene.cylinders,
        scene.cones,
        scene.toruses,
        scene.models,
    )
    # ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

    # JEWELRY STORE:
    # Ground Floor:+++++++++++++++++++++++++++++++++++++++++++++++++

    cubes[JEWELRY_STORE] = cubesphere(500.0, 1, False)
    m = IDENTITY
    m = translate(m, vec3(-9500.0, -300.0, -2850.0))
    m = rotate(m, radians(-90.0), Y)
    m = scale(m, vec3(3.0, 2.1, 9.2))
    models[JEWELRY_STORE].append(m)
    scene.cube_buffers(JEWELRY_STORE)

    # JEWELRY_GROUND
    cubes[JEWELRY_GROUND] = cubesphere(500.0, 1, False)
    m = IDENTITY
    m = translate(m, vec3(-9500.0, -900.0, -2850.0))  # oldZ = -2850 , I added 13150
    m = rotate(m, radians(-90.0), Y)
    m = scale(m, vec3(3.0, 0.005, 9.2))
    models[JEWELRY_GROUND].append(m)
    cubes[JEWELRY_GROUND] = cubes[JEWELRY_GROUND].reversed()
    scene.cube_buffers(JEWELRY_GROUND)

    # CIRCLE_LIGHT8:
    cylinders[CIRCLE_LIGHT8] = cylinder(80.0, 80.0, 10.0, 6, 1, False, 2)
    m = IDENTITY
    m = translate(m, vec3(-9500 + 320.0, 280.0, -2900.0))
    models[CIRCLE_LIGHT8].append(m)
    m = translate(m, vec3(-1500.0, 0.0, 0.0))
    models[CIRCLE_LIGHT8].append(m)
    m = translate(m, vec3(3000.0, 0.0, 0.0))
    models[CIRCLE_LIGHT8].append(m)
    scene.cylinder_buffers(CIRCLE_LIGHT8)

    # DISPLAY_BASE:
    cubes[DISPLAY_BASE] = cubesphere(400.0, 1, True)
    m = IDENTITY
    m = translate(m, vec3(-9900.0, -700.0, -2300.0))
    m = scale(m, vec3(9.5, 0.8, 1.0))
    models[DISPLAY_BASE].append(m)
    m = IDENTITY
    m = translate(m, vec3(-9900.0, -280.0, -2300.0))
    m = scale(m, vec3(9.5, 0.1, 1.0))
    models[DISPLAY_BASE].append(m)
    m = IDENTITY
    m = translate(m, vec3(-9900.0, -700.0, -3500.0))
    m = scale(m, vec3(9.5, 0.8, 1.0))
    models[DISPLAY_BASE].append(m)
    scene.cube_buffers(DISPLAY_BASE)

    # DISPLAY_VIEW:
    cubes[DISPLAY_VIEW] = cubesphere(400.0, 1, True)
    m = IDENTITY
    m = translate(m, vec3(-9900.0, -400.0, -2300.0))
    m = scale(m, vec3(9.5, 0.4, 1.0))
    models[DISPLAY_VIEW].append(m)
    m = IDENTITY
    m = translate(m, vec3(-9900.0, -100.0, -2300.0))
    m = scale(m, vec3(9.5, 0.6, 1.0))
    models[DISPLAY_VIEW].append(m)
    m = IDENTITY
    m = translate(m, vec3(-9900.0, -400.0, -3500.0))
    m = scale(m, vec3(9.5, 0.4, 1.0))
    models[DISPLAY_VIEW].append(m)
    scene.cube_buffers(DISPLAY_VIEW)

    # CASHIER8:
    cubes[CASHIER8] = cubesphere(200.0, 1, True)
    m = IDENTITY
    m = translate(m, vec3(-7150.0, -710.0, -3050.0))
    m = scale(m, vec3(1.0, 1.4, 3.0))
    models[CASHIER8].append(m)
    scene.cube_buffers(CASHIER8)

    # SCREEN:
    cubes[SCREEN] = cubesphere(50.0, 1, True)
    m = IDENTITY
    m = translate(m, vec3(-7150.0, -460.0, -3050.0))
    m = rotate(m, radians(189.0), Y)
    m = scale(m, vec3(0.1, 1.6, 2.8))
    models[SCREEN].append(m)
    m = translate(m, vec3(0.0, -35.0, 0.0))
    m = scale(m, vec3(2.0, 0.6, 0.2))
    models[SCREEN].append(m)
    scene.cube_buffers(SCREEN)

    # JEW1:
    toruses[JEW1] = torus(30.0 * 1.0, 30.0 * 0.2, 36, 4, True, 2)
    m = IDENTITY
    m = translate(m, vec3(-12000.0, -490.0, -2210.0))
    models[JEW1].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW1].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW1].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW1].append(m)
    m = translate(m, vec3(700.0, 0.0, 0.0))
    models[JEW1].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW1].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW1].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW1].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW1].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW1].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW1].append(m)
    scene.torus_buffers(JEW1)

    # JEW2:
    toruses[JEW2] = torus(30.0 * 1.0, 30.0 * 0.2, 23, 4, False, 2)
    m = IDENTITY
    m = translate(m, vec3(-12000.0, -490.0, -2410.0))
    models[JEW2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW2].append(m)
    m = translate(m, vec3(700.0, 0.0, 0.0))
    models[JEW2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW2].append(m)
    scene.torus_buffers(JEW2)

    # JEW3:
    toruses[JEW3] = torus(10.0 * 1.0, 10.0 * 0.2, 10, 9, True, 3)
    m = IDENTITY
    m = translate(m, vec3(-11600.0, -490.0, -2210.0))
    models[JEW3].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW3].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW3].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW3].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW3].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW3].append(m)
    m = translate(m, vec3(1000.0, 0.0, 0.0))
    models[JEW3].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW3].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW3].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW3].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW3].append(m)
    scene.torus_buffers(JEW3)

    # STONE:
    cylinders[STONE] = cylinder(4.3 * 1.2, 4.3 * 0.6, 1.5, 6, 11, False, 2)
    m = IDENTITY
    m = translate(m, vec3(-11600.0, -477.0, -2410.0))
    models[STONE].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE].append(m)
    m = translate(m, vec3(1000.0, 0.0, 0.0))
    models[STONE].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE].append(m)
    scene.cylinder_buffers(STONE)

    # JEW4:
    toruses[JEW4] = torus(10.0 * 1.0, 10.0 * 0.2, 10, 9, False, 3)
    m = IDENTITY
    m = translate(m, vec3(-11600.0, -490.0, -2410.0))
    models[JEW4].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW4].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW4].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW4].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW4].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW4].append(m)
    m = translate(m, vec3(1000.0, 0.0, 0.0))
    models[JEW4].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW4].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW4].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW4].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW4].append(m)
    scene.torus_buffers(JEW4)

    # STONE2:
    cylinders[STONE2] = cylinder(4.2 * 0.3, 4.0 * 0.55, 1.7, 6, 11, False, 2)
    m = IDENTITY
    m = translate(m, vec3(-11600.0, -477.0, -2210.0))
    models[STONE2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE2].append(m)
    m = translate(m, vec3(1000.0, 0.0, 0.0))
    models[STONE2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE2].append(m)
    scene.cylinder_buffers(STONE2)

    # JEW5:
    toruses[JEW5] = torus(5.0 * 1.0, 5.0 * 0.7, 14, 5, True, 2)
    m = IDENTITY
    m = translate(m, vec3(-9500.0, -477.0, -2210.0))
    m = scale(m, vec3(1.0, 1.0, 2.0))
    models[JEW5].append(m)
    m = translate(m, vec3(20.0, 0.0, 0.0))
    models[JEW5].append(m)
    for _ in range(0, 5):
        m = translate(m, vec3(80.0, 0.0, 0.0))
        models[JEW5].append(m)
        m = translate(m, vec3(20.0, 0.0, 0.0))
        models[JEW5].append(m)
    scene.torus_buffers(JEW5)

    # JEW6:
    toruses[JEW6] = torus(5.0 * 1.0, 5.0 * 0.7, 14, 5, True, 2)
    m = IDENTITY
    m = translate(m, vec3(-9500.0, -477.0, -2410.0))
    models[JEW6].append(m)
    m = translate(m, vec3(20.0, 0.0, 0.0))
    models[JEW6].append(m)
    for _ in range(0, 5):
        m = translate(m, vec3(80.0, 0.0, 0.0))
        models[JEW6].append(m)
        m = translate(m, vec3(20.0, 0.0, 0.0))
        models[JEW6].append(m)
    scene.torus_buffers(JEW6)

    # JEW7:
    toruses[JEW7] = torus(5.0 * 0.01, 5.0 * 0.9, 3, 3, True, 2)
    m = IDENTITY
    m = translate(m, vec3(-9000.0, -477.0, -2210.0))
    m = scale(m, vec3(1.0, 1.0, 2.0))
    models[JEW7].append(m)
    m = translate(m, vec3(20.0, 0.0, 0.0))
    models[JEW7].append(m)
    for _ in range(0, 5):
        m = translate(m, vec3(80.0, 0.0, 0.0))
        models[JEW7].append(m)
        m = translate(m, vec3(20.0, 0.0, 0.0))
        models[JEW7].append(m)
    scene.torus_buffers(JEW7)

    # JEW8:
    toruses[JEW8] = torus(13.0 * 0.01, 13.0 * 0.3, 11, 5, True, 2)
    m = IDENTITY
    m = translate(m, vec3(-9000.0, -477.0, -2410.0))
    models[JEW8].append(m)
    m = translate(m, vec3(20.0, 0.0, 0.0))
    models[JEW8].append(m)
    for _ in range(0, 5):
        m = translate(m, vec3(80.0, 0.0, 0.0))
        models[JEW8].append(m)
        m = translate(m, vec3(20.0, 0.0, 0.0))
        models[JEW8].append(m)
    scene.torus_buffers(JEW8)

    cones[JEW9] = cone(60.0 * 1.5, 60.0 * 1.2, 4, 1, False, 2)
    m = IDENTITY
    m = translate(m, vec3(-8300.0, -440.0, -2210.0))
    models[JEW9].append(m)
    scene.cone_buffers(JEW9)

    cylinders[JEW10] = cylinder(10.0 * 1.0, 10.0 * 1.0, 10.0 * 0.2, 36, 1, True, 2)
    m = IDENTITY
    m = translate(m, vec3(-8100.0, -480.0, -2210.0))
    models[JEW10].append(m)
    for _ in range(0, 7):
        m = translate(m, vec3(50.0, 0.0, 0.0))
        models[JEW10].append(m)
    scene.cylinder_buffers(JEW10)

    cylinders[JEW11] = cylinder(10.0 * 1.0, 10.0 * 1.0, 10.0 * 0.2, 36, 1, True, 2)
    m = IDENTITY
    m = translate(m, vec3(-8100.0, -480.0, -2410.0))
    for _ in range(0, 8):
        models[JEW11].append(m)
        m = translate(m, vec3(50.0, 0.0, 0.0))
    scene.cylinder_buffers(JEW11)

    # second display:
    # JEW1:
    toruses[JEW1] = torus(30.0 * 1.0, 30.0 * 0.2, 36, 4, True, 2)
    m = IDENTITY
    m = translate(m, vec3(-12000.0, -490.0, -2210.0 - 1200.0))
    models[JEW1].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW1].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW1].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW1].append(m)
    m = translate(m, vec3(700.0, 0.0, 0.0))
    models[JEW1].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW1].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW1].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW1].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW1].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW1].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW1].append(m)
    scene.torus_buffers(JEW1)

    # JEW2:
    toruses[JEW2] = torus(30.0 * 1.0, 30.0 * 0.2, 23, 4, False, 2)
    m = IDENTITY
    m = translate(m, vec3(-12000.0, -490.0, -2410.0 - 1200.0))
    models[JEW2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW2].append(m)
    m = translate(m, vec3(700.0, 0.0, 0.0))
    models[JEW2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW2].append(m)
    scene.torus_buffers(JEW2)

    # JEW3:
    toruses[JEW3] = torus(10.0 * 1.0, 10.0 * 0.2, 10, 9, True, 3)
    m = IDENTITY
    m = translate(m, vec3(-11600.0, -490.0, -2210.0 - 1200.0))
    models[JEW3].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW3].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW3].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW3].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW3].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW3].append(m)
    m = translate(m, vec3(1000.0, 0.0, 0.0))
    models[JEW3].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW3].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW3].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW3].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW3].append(m)
    scene.torus_buffers(JEW3)

    # STONE:
    cylinders[STONE] = cylinder(4.3 * 1.2, 4.3 * 0.6, 1.5, 6, 11, False, 2)
    m = IDENTITY
    m = translate(m, vec3(-11600.0, -477.0, -2410.0 - 1200.0))
    models[STONE].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE].append(m)
    m = translate(m, vec3(1000.0, 0.0, 0.0))
    models[STONE].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE].append(m)
    scene.cylinder_buffers(STONE)

    # JEW4:
    toruses[JEW4] = torus(10.0 * 1.0, 10.0 * 0.2, 10, 9, False, 3)
    m = IDENTITY
    m = translate(m, vec3(-11600.0, -490.0, -2410.0 - 1200.0))
    models[JEW4].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW4].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW4].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW4].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW4].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW4].append(m)
    m = translate(m, vec3(1000.0, 0.0, 0.0))
    models[JEW4].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW4].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW4].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW4].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW4].append(m)
    scene.torus_buffers(JEW4)

    # STONE2:
    cylinders[STONE2] = cylinder(4.2 * 0.3, 4.0 * 0.55, 1.7, 6, 11, False, 2)
    m = IDENTITY
    m = translate(m, vec3(-11600.0, -477.0, -2210.0 - 1200.0))
    models[STONE2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE2].append(m)
    m = translate(m, vec3(1000.0, 0.0, 0.0))
    models[STONE2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE2].append(m)
    scene.cylinder_buffers(STONE2)

    # JEW5:
    toruses[JEW5] = torus(5.0 * 1.0, 5.0 * 0.7, 14, 5, True, 2)
    m = IDENTITY
    m = translate(m, vec3(-9500.0, -477.0, -2210.0 - 1200.0))
    m = scale(m, vec3(1.0, 1.0, 2.0))
    models[JEW5].append(m)
    m = translate(m, vec3(20.0, 0.0, 0.0))
    models[JEW5].append(m)
    for _ in range(0, 5):
        m = translate(m, vec3(80.0, 0.0, 0.0))
        models[JEW5].append(m)
        m = translate(m, vec3(20.0, 0.0, 0.0))
        models[JEW5].append(m)
    scene.torus_buffers(JEW5)

    # JEW6:
    toruses[JEW6] = torus(5.0 * 1.0, 5.0 * 0.7, 14, 5, True, 2)
    m = IDENTITY
    m = translate(m, vec3(-9500.0, -477.0, -2410.0 - 1200.0))
    models[JEW6].append(m)
    m = translate(m, vec3(20.0, 0.0, 0.0))
    models[JEW6].append(m)
    for _ in range(0, 5):
        m = translate(m, vec3(80.0, 0.0, 0.0))
        models[JEW6].append(m)
        m = translate(m, vec3(20.0, 0.0, 0.0))
        models[JEW6].append(m)
    scene.torus_buffers(JEW6)

    # JEW7:
    toruses[JEW7] = torus(5.0 * 0.01, 5.0 * 0.9, 3, 3, True, 2)
    m = IDENTITY
    m = translate(m, vec3(-9000.0, -477.0, -2210.0 - 1200.0))
    m = scale(m, vec3(1.0, 1.0, 2.0))
    models[JEW7].append(m)
    m = translate(m, vec3(20.0, 0.0, 0.0))
    models[JEW7].append(m)
    for _ in range(0, 5):
        m = translate(m, vec3(80.0, 0.0, 0.0))
        models[JEW7].append(m)
        m = translate(m, vec3(20.0, 0.0, 0.0))
        models[JEW7].append(m)
    scene.torus_buffers(JEW7)

    # JEW8:
    toruses[JEW8] = torus(13.0 * 0.01, 13.0 * 0.3, 11, 5, True, 2)
    m = IDENTITY
    m = translate(m, vec3(-9000.0, -477.0, -2410.0 - 1200.0))
    models[JEW8].append(m)
    m = translate(m, vec3(20.0, 0.0, 0.0))
    models[JEW8].append(m)
    for _ in range(0, 5):
        m = translate(m, vec3(80.0, 0.0, 0.0))
        models[JEW8].append(m)
        m = translate(m, vec3(20.0, 0.0, 0.0))
        models[JEW8].append(m)
    scene.torus_buffers(JEW8)

    cones[JEW9] = cone(60.0 * 1.5, 60.0 * 1.2, 4, 1, False, 2)
    m = IDENTITY
    m = translate(m, vec3(-8300.0, -440.0, -2210.0 - 1200.0))
    models[JEW9].append(m)
    scene.cone_buffers(JEW9)

    cylinders[JEW10] = cylinder(10.0 * 1.0, 10.0 * 1.0, 10.0 * 0.2, 36, 1, True, 2)
    m = IDENTITY
    m = translate(m, vec3(-8100.0, -480.0, -2210.0 - 1200.0))
    models[JEW10].append(m)
    for _ in range(0, 7):
        m = translate(m, vec3(50.0, 0.0, 0.0))
        models[JEW10].append(m)
    scene.cylinder_buffers(JEW10)

    cylinders[JEW11] = cylinder(10.0 * 1.0, 10.0 * 1.0, 10.0 * 0.2, 36, 1, True, 2)
    m = IDENTITY
    m = translate(m, vec3(-8100.0, -480.0, -2410.0 - 1200.0))
    for _ in range(0, 8):
        models[JEW11].append(m)
        m = translate(m, vec3(50.0, 0.0, 0.0))
    scene.cylinder_buffers(JEW11)

    # JEW12:
    toruses[JEW12] = torus(50.0 * 1.3, 50.0 * 0.15, 20, 16, True, 3)
    m = IDENTITY
    m = translate(m, vec3(-12000.0, -100.0, -2210.0))
    m = rotate(m, radians(-20.0), X)
    m = scale(m, vec3(1.0, 1.7, 1.0))
    models[JEW12].append(m)
    for i in frange(700.0, 4000.0, 700.0):
        m = IDENTITY
        m = translate(m, vec3(-12000.0 + i, -100.0, -2210.0))
        m = rotate(m, radians(-20.0), X)
        m = scale(m, vec3(1.0, 1.7, 1.0))
        models[JEW12].append(m)
    scene.torus_buffers(JEW12)

    # JEW13:
    toruses[JEW13] = torus(50.0 * 1.3, 50.0 * 0.15, 20, 16, False, 3)
    m = IDENTITY
    m = translate(m, vec3(-11600.0, -100.0, -2210.0))
    m = rotate(m, radians(-20.0), X)
    m = scale(m, vec3(1.0, 1.7, 1.0))
    models[JEW13].append(m)
    for i in frange(700.0, 4000.0, 700.0):
        m = IDENTITY
        m = translate(m, vec3(-11600.0 + i, -100.0, -2210.0))
        m = rotate(m, radians(-20.0), X)
        m = scale(m, vec3(1.0, 1.7, 1.0))
        models[JEW13].append(m)
    scene.torus_buffers(JEW13)

    # SHOP_BLOOR
    m = IDENTITY
    m = translate(m, vec3(-9770.0, -280.0, -2000.0))
    m = scale(m, vec3(41.0, 9.8, 0.05))
    models[SHOP_BLOOR].append(m)
    m = IDENTITY
    m = translate(m, vec3(-7120.0, 50.0, -2000.0))
    m = scale(m, vec3(4.4, 4.0, 0.05))
    models[SHOP_BLOOR].append(m)
    scene.cube_buffers(SHOP_BLOOR)
    # ----------------------------------------------------------------------------------------
    # First Floor:+++++++++++++++++++++++++++++++++++++++++++++++++

    cubes[JEWELRY_STORE] = cubesphere(500.0, 1, False)
    m = IDENTITY
    m = translate(m, vec3(-9500.0, -300.0 + 1300.0, -2850.0))
    m = rotate(m, radians(-90.0), Y)
    m = scale(m, vec3(3.0, 2.1, 9.2))
    models[JEWELRY_STORE].append(m)
    scene.cube_buffers(JEWELRY_STORE)

    # JEWELRY_GROUND
    cubes[JEWELRY_GROUND] = cubesphere(500.0, 1, False)
    m = IDENTITY
    m = translate(m, vec3(-9500.0, -900.0 + 1300.0, -2850.0))  # oldZ = -2850 , I added 13150
    m = rotate(m, radians(-90.0), Y)
    m = scale(m, vec3(3.0, 0.005, 9.2))
    models[JEWELRY_GROUND].append(m)
    cubes[JEWELRY_GROUND] = cubes[JEWELRY_GROUND].reversed()
    scene.cube_buffers(JEWELRY_GROUND)

    # CIRCLE_LIGHT8:
    cylinders[CIRCLE_LIGHT8] = cylinder(80.0, 80.0, 10.0, 6, 1, False, 2)
    m = IDENTITY
    m = translate(m, vec3(-9500 + 320.0, 280.0 + 1300.0, -2900.0))
    models[CIRCLE_LIGHT8].append(m)
    m = translate(m, vec3(-1500.0, 0.0, 0.0))
    models[CIRCLE_LIGHT8].append(m)
    m = translate(m, vec3(3000.0, 0.0, 0.0))
    models[CIRCLE_LIGHT8].append(m)
    scene.cylinder_buffers(CIRCLE_LIGHT8)

    # DISPLAY_BASE:
    cubes[DISPLAY_BASE] = cubesphere(400.0, 1, True)
    m = IDENTITY
    m = translate(m, vec3(-9900.0, -700.0 + 1300.0, -2300.0))
    m = scale(m, vec3(9.5, 0.8, 1.0))
    models[DISPLAY_BASE].append(m)
    m = IDENTITY
    m = translate(m, vec3(-9900.0, -280.0 + 1300.0, -2300.0))
    m = scale(m, vec3(9.5, 0.1, 1.0))
    models[DISPLAY_BASE].append(m)
    m = IDENTITY
    m = translate(m, vec3(-9900.0, -700.0 + 1300.0, -3500.0))
    m = scale(m, vec3(9.5, 0.8, 1.0))
    models[DISPLAY_BASE].append(m)
    scene.cube_buffers(DISPLAY_BASE)

    # DISPLAY_VIEW:
    cubes[DISPLAY_VIEW] = cubesphere(400.0, 1, True)
    m = IDENTITY
    m = translate(m, vec3(-9900.0, -400.0 + 1300.0, -2300.0))
    m = scale(m, vec3(9.5, 0.4, 1.0))
    models[DISPLAY_VIEW].append(m)
    m = IDENTITY
    m = translate(m, vec3(-9900.0, -100.0 + 1300.0, -2300.0))
    m = scale(m, vec3(9.5, 0.6, 1.0))
    models[DISPLAY_VIEW].append(m)
    m = IDENTITY
    m = translate(m, vec3(-9900.0, -400.0 + 1300.0, -3500.0))
    m = scale(m, vec3(9.5, 0.4, 1.0))
    models[DISPLAY_VIEW].append(m)
    scene.cube_buffers(DISPLAY_VIEW)

    # CASHIER8:
    cubes[CASHIER8] = cubesphere(200.0, 1, True)
    m = IDENTITY
    m = translate(m, vec3(-7150.0, -710.0 + 1300.0, -3050.0))
    m = scale(m, vec3(1.0, 1.4, 3.0))
    models[CASHIER8].append(m)
    scene.cube_buffers(CASHIER8)

    # SCREEN:
    cubes[SCREEN] = cubesphere(50.0, 1, True)
    m = IDENTITY
    m = translate(m, vec3(-7150.0, -460.0 + 1300.0, -3050.0))
    m = rotate(m, radians(189.0), Y)
    m = scale(m, vec3(0.1, 1.6, 2.8))
    models[SCREEN].append(m)
    m = translate(m, vec3(0.0, -35.0, 0.0))
    m = scale(m, vec3(2.0, 0.6, 0.2))
    models[SCREEN].append(m)
    scene.cube_buffers(SCREEN)

    # JEW1:
    toruses[JEW1] = torus(30.0 * 1.0, 30.0 * 0.2, 36, 4, True, 2)
    m = IDENTITY
    m = translate(m, vec3(-12000.0, -490.0 + 1300.0, -2210.0))
    models[JEW1].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW1].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW1].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW1].append(m)
    m = translate(m, vec3(700.0, 0.0, 0.0))
    models[JEW1].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW1].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW1].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW1].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW1].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW1].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW1].append(m)
    scene.torus_buffers(JEW1)

    # JEW2:
    toruses[JEW2] = torus(30.0 * 1.0, 30.0 * 0.2, 23, 4, False, 2)
    m = IDENTITY
    m = translate(m, vec3(-12000.0, -490.0 + 1300.0, -2410.0))
    models[JEW2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW2].append(m)
    m = translate(m, vec3(700.0, 0.0, 0.0))
    models[JEW2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW2].append(m)
    scene.torus_buffers(JEW2)

    # JEW3:
    toruses[JEW3] = torus(10.0 * 1.0, 10.0 * 0.2, 10, 9, True, 3)
    m = IDENTITY
    m = translate(m, vec3(-11600.0, -490.0 + 1300.0, -2210.0))
    models[JEW3].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW3].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW3].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW3].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW3].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW3].append(m)
    m = translate(m, vec3(1000.0, 0.0, 0.0))
    models[JEW3].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW3].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW3].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW3].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW3].append(m)
    scene.torus_buffers(JEW3)

    # STONE:
    cylinders[STONE] = cylinder(4.3 * 1.2, 4.3 * 0.6, 1.5, 6, 11, False, 2)
    m = IDENTITY
    m = translate(m, vec3(-11600.0, -477.0 + 1300.0, -2410.0))
    models[STONE].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE].append(m)
    m = translate(m, vec3(1000.0, 0.0, 0.0))
    models[STONE].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE].append(m)
    scene.cylinder_buffers(STONE)

    # JEW4:
    toruses[JEW4] = torus(10.0 * 1.0, 10.0 * 0.2, 10, 9, False, 3)
    m = IDENTITY
    m = translate(m, vec3(-11600.0, -490.0 + 1300.0, -2410.0))
    models[JEW4].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW4].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW4].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW4].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW4].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW4].append(m)
    m = translate(m, vec3(1000.0, 0.0, 0.0))
    models[JEW4].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW4].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW4].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW4].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW4].append(m)
    scene.torus_buffers(JEW4)

    # STONE2:
    cylinders[STONE2] = cylinder(4.2 * 0.3, 4.0 * 0.55, 1.7, 6, 11, False, 2)
    m = IDENTITY
    m = translate(m, vec3(-11600.0, -477.0 + 1300.0, -2210.0))
    models[STONE2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE2].append(m)
    m = translate(m, vec3(1000.0, 0.0, 0.0))
    models[STONE2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE2].append(m)
    scene.cylinder_buffers(STONE2)

    # JEW5:
    toruses[JEW5] = torus(5.0 * 1.0, 5.0 * 0.7, 14, 5, True, 2)
    m = IDENTITY
    m = translate(m, vec3(-9500.0, -477.0 + 1300.0, -2210.0))
    m = scale(m, vec3(1.0, 1.0, 2.0))
    models[JEW5].append(m)
    m = translate(m, vec3(20.0, 0.0, 0.0))
    models[JEW5].append(m)
    for _ in range(0, 5):
        m = translate(m, vec3(80.0, 0.0, 0.0))
        models[JEW5].append(m)
        m = translate(m, vec3(20.0, 0.0, 0.0))
        models[JEW5].append(m)
    scene.torus_buffers(JEW5)

    # JEW6:
    toruses[JEW6] = torus(5.0 * 1.0, 5.0 * 0.7, 14, 5, True, 2)
    m = IDENTITY
    m = translate(m, vec3(-9500.0, -477.0 + 1300.0, -2410.0))
    models[JEW6].append(m)
    m = translate(m, vec3(20.0, 0.0, 0.0))
    models[JEW6].append(m)
    for _ in range(0, 5):
        m = translate(m, vec3(80.0, 0.0, 0.0))
        models[JEW6].append(m)
        m = translate(m, vec3(20.0, 0.0, 0.0))
        models[JEW6].append(m)
    scene.torus_buffers(JEW6)

    # JEW7:
    toruses[JEW7] = torus(5.0 * 0.01, 5.0 * 0.9, 3, 3, True, 2)
    m = IDENTITY
    m = translate(m, vec3(-9000.0, -477.0 + 1300.0, -2210.0))
    m = scale(m, vec3(1.0, 1.0, 2.0))
    models[JEW7].append(m)
    m = translate(m, vec3(20.0, 0.0, 0.0))
    models[JEW7].append(m)
    for _ in range(0, 5):
        m = translate(m, vec3(80.0, 0.0, 0.0))
        models[JEW7].append(m)
        m = translate(m, vec3(20.0, 0.0, 0.0))
        models[JEW7].append(m)
    scene.torus_buffers(JEW7)

    # JEW8:
    toruses[JEW8] = torus(13.0 * 0.01, 13.0 * 0.3, 11, 5, True, 2)
    m = IDENTITY
    m = translate(m, vec3(-9000.0, -477.0 + 1300.0, -2410.0))
    models[JEW8].append(m)
    m = translate(m, vec3(20.0, 0.0, 0.0))
    models[JEW8].append(m)
    for _ in range(0, 5):
        m = translate(m, vec3(80.0, 0.0, 0.0))
        models[JEW8].append(m)
        m = translate(m, vec3(20.0, 0.0, 0.0))
        models[JEW8].append(m)
    scene.torus_buffers(JEW8)

    cones[JEW9] = cone(60.0 * 1.5, 60.0 * 1.2, 4, 1, False, 2)
    m = IDENTITY
    m = translate(m, vec3(-8300.0, -440.0 + 1300.0, -2210.0))
    models[JEW9].append(m)
    scene.cone_buffers(JEW9)

    cylinders[JEW10] = cylinder(10.0 * 1.0, 10.0 * 1.0, 10.0 * 0.2, 36, 1, True, 2)
    m = IDENTITY
    m = translate(m, vec3(-8100.0, -480.0 + 1300.0, -2210.0))
    models[JEW10].append(m)
    for _ in range(0, 7):
        m = translate(m, vec3(50.0, 0.0, 0.0))
        models[JEW10].append(m)
    scene.cylinder_buffers(JEW10)

    cylinders[JEW11] = cylinder(10.0 * 1.0, 10.0 * 1.0, 10.0 * 0.2, 36, 1, True, 2)
    m = IDENTITY
    m = translate(m, vec3(-8100.0, -480.0 + 1300.0, -2410.0))
    for _ in range(0, 8):
        models[JEW11].append(m)
        m = translate(m, vec3(50.0, 0.0, 0.0))
    scene.cylinder_buffers(JEW11)

    # second display:
    # JEW1:
    toruses[JEW1] = torus(30.0 * 1.0, 30.0 * 0.2, 36, 4, True, 2)
    m = IDENTITY
    m = translate(m, vec3(-12000.0, -490.0 + 1300.0, -2210.0 - 1200.0))
    models[JEW1].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW1].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW1].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW1].append(m)
    m = translate(m, vec3(700.0, 0.0, 0.0))
    models[JEW1].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW1].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW1].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW1].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW1].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW1].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW1].append(m)
    scene.torus_buffers(JEW1)

    # JEW2:
    toruses[JEW2] = torus(30.0 * 1.0, 30.0 * 0.2, 23, 4, False, 2)
    m = IDENTITY
    m = translate(m, vec3(-12000.0, -490.0 + 1300.0, -2410.0 - 1200.0))
    models[JEW2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW2].append(m)
    m = translate(m, vec3(700.0, 0.0, 0.0))
    models[JEW2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW2].append(m)
    scene.torus_buffers(JEW2)

    # JEW3:
    toruses[JEW3] = torus(10.0 * 1.0, 10.0 * 0.2, 10, 9, True, 3)
    m = IDENTITY
    m = translate(m, vec3(-11600.0, -490.0 + 1300.0, -2210.0 - 1200.0))
    models[JEW3].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW3].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW3].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW3].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW3].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW3].append(m)
    m = translate(m, vec3(1000.0, 0.0, 0.0))
    models[JEW3].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW3].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW3].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW3].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW3].append(m)
    scene.torus_buffers(JEW3)

    # STONE:
    cylinders[STONE] = cylinder(4.3 * 1.2, 4.3 * 0.6, 1.5, 6, 11, False, 2)
    m = IDENTITY
    m = translate(m, vec3(-11600.0, -477.0 + 1300.0, -2410.0 - 1200.0))
    models[STONE].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE].append(m)
    m = translate(m, vec3(1000.0, 0.0, 0.0))
    models[STONE].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE].append(m)
    scene.cylinder_buffers(STONE)

    # JEW4:
    toruses[JEW4] = torus(10.0 * 1.0, 10.0 * 0.2, 10, 9, False, 3)
    m = IDENTITY
    m = translate(m, vec3(-11600.0, -490.0 + 1300.0, -2410.0 - 1200.0))
    models[JEW4].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW4].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW4].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW4].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW4].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW4].append(m)
    m = translate(m, vec3(1000.0, 0.0, 0.0))
    models[JEW4].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW4].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW4].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW4].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW4].append(m)
    scene.torus_buffers(JEW4)

    # STONE2:
    cylinders[STONE2] = cylinder(4.2 * 0.3, 4.0 * 0.55, 1.7, 6, 11, False, 2)
    m = IDENTITY
    m = translate(m, vec3(-11600.0, -477.0 + 1300.0, -2210.0 - 1200.0))
    models[STONE2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE2].append(m)
    m = translate(m, vec3(1000.0, 0.0, 0.0))
    models[STONE2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE2].append(m)
    scene.cylinder_buffers(STONE2)

    # JEW5:
    toruses[JEW5] = torus(5.0 * 1.0, 5.0 * 0.7, 14, 5, True, 2)
    m = IDENTITY
    m = translate(m, vec3(-9500.0, -477.0 + 1300.0, -2210.0 - 1200.0))
    m = scale(m, vec3(1.0, 1.0, 2.0))
    models[JEW5].append(m)
    m = translate(m, vec3(20.0, 0.0, 0.0))
    models[JEW5].append(m)
    for _ in range(0, 5):
        m = translate(m, vec3(80.0, 0.0, 0.0))
        models[JEW5].append(m)
        m = translate(m, vec3(20.0, 0.0, 0.0))
        models[JEW5].append(m)
    scene.torus_buffers(JEW5)

    # JEW6:
    toruses[JEW6] = torus(5.0 * 1.0, 5.0 * 0.7, 14, 5, True, 2)
    m = IDENTITY
    m = translate(m, vec3(-9500.0, -477.0 + 1300.0, -2410.0 - 1200.0))
    models[JEW6].append(m)
    m = translate(m, vec3(20.0, 0.0, 0.0))
    models[JEW6].append(m)
    for _ in range(0, 5):
        m = translate(m, vec3(80.0, 0.0, 0.0))
        models[JEW6].append(m)
        m = translate(m, vec3(20.0, 0.0, 0.0))
        models[JEW6].append(m)
    scene.torus_buffers(JEW6)

    # JEW7:
    toruses[JEW7] = torus(5.0 * 0.01, 5.0 * 0.9, 3, 3, True, 2)
    m = IDENTITY
    m = translate(m, vec3(-9000.0, -477.0 + 1300.0, -2210.0 - 1200.0))
    m = scale(m, vec3(1.0, 1.0, 2.0))
    models[JEW7].append(m)
    m = translate(m, vec3(20.0, 0.0, 0.0))
    models[JEW7].append(m)
    for _ in range(0, 5):
        m = translate(m, vec3(80.0, 0.0, 0.0))
        models[JEW7].append(m)
        m = translate(m, vec3(20.0, 0.0, 0.0))
        models[JEW7].append(m)
    scene.torus_buffers(JEW7)

    # JEW8:
    toruses[JEW8] = torus(13.0 * 0.01, 13.0 * 0.3, 11, 5, True, 2)
    m = IDENTITY
    m = translate(m, vec3(-9000.0, -477.0 + 1300.0, -2410.0 - 1200.0))
    models[JEW8].append(m)
    m = translate(m, vec3(20.0, 0.0, 0.0))
    models[JEW8].append(m)
    for _ in range(0, 5):
        m = translate(m, vec3(80.0, 0.0, 0.0))
        models[JEW8].append(m)
        m = translate(m, vec3(20.0, 0.0, 0.0))
        models[JEW8].append(m)
    scene.torus_buffers(JEW8)

    cones[JEW9] = cone(60.0 * 1.5, 60.0 * 1.2, 4, 1, False, 2)
    m = IDENTITY
    m = translate(m, vec3(-8300.0, -440.0 + 1300.0, -2210.0 - 1200.0))
    models[JEW9].append(m)
    scene.cone_buffers(JEW9)

    cylinders[JEW10] = cylinder(10.0 * 1.0, 10.0 * 1.0, 10.0 * 0.2, 36, 1, True, 2)
    m = IDENTITY
    m = translate(m, vec3(-8100.0, -480.0 + 1300.0, -2210.0 - 1200.0))
    models[JEW10].append(m)
    for _ in range(0, 7):
        m = translate(m, vec3(50.0, 0.0, 0.0))
        models[JEW10].append(m)
    scene.cylinder_buffers(JEW10)

    cylinders[JEW11] = cylinder(10.0 * 1.0, 10.0 * 1.0, 10.0 * 0.2, 36, 1, True, 2)
    m = IDENTITY
    m = translate(m, vec3(-8100.0, -480.0 + 1300.0, -2410.0 - 1200.0))
    for _ in range(0, 8):
        models[JEW11].append(m)
        m = translate(m, vec3(50.0, 0.0, 0.0))
    scene.cylinder_buffers(JEW11)

    # JEW12:
    toruses[JEW12] = torus(50.0 * 1.3, 50.0 * 0.15, 20, 16, True, 3)
    m = IDENTITY
    m = translate(m, vec3(-12000.0, -100.0 + 1300.0, -2210.0))
    m = rotate(m, radians(-20.0), X)
    m = scale(m, vec3(1.0, 1.7, 1.0))
    models[JEW12].append(m)
    for i in frange(700.0, 4000.0, 700.0):
        m = IDENTITY
        m = translate(m, vec3(-12000.0 + i, -100.0 + 1300.0, -2210.0))
        m = rotate(m, radians(-20.0), X)
        m = scale(m, vec3(1.0, 1.7, 1.0))
        models[JEW12].append(m)
    scene.torus_buffers(JEW12)

    # JEW13:
    toruses[JEW13] = torus(50.0 * 1.3, 50.0 * 0.15, 20, 16, False, 3)
    m = IDENTITY
    m = translate(m, vec3(-11600.0, -100.0 + 1300.0, -2210.0))
    m = rotate(m, radians(-20.0), X)
    m = scale(m, vec3(1.0, 1.7, 1.0))
    models[JEW13].append(m)
    for i in frange(700.0, 4000.0, 700.0):
        m = IDENTITY
        m = translate(m, vec3(-11600.0 + i, -100.0 + 1300.0, -2210.0))
        m = rotate(m, radians(-20.0), X)
        m = scale(m, vec3(1.0, 1.7, 1.0))
        models[JEW13].append(m)
    scene.torus_buffers(JEW13)

    # SHOP_BLOOR
    m = IDENTITY
    m = translate(m, vec3(-9780.0, -280.0 + 1300.0, -2000.0))
    m = scale(m, vec3(41.0, 9.8, 0.05))
    models[SHOP_BLOOR].append(m)
    m = IDENTITY
    m = translate(m, vec3(-7120.0, 50.0 + 1300.0, -2000.0))
    m = scale(m, vec3(4.4, 4.0, 0.05))
    models[SHOP_BLOOR].append(m)
    scene.cube_buffers(SHOP_BLOOR)
    # --------------------------------------------------------------------------------------------
    # Second Floor:+++++++++++++++++++++++++++++++++++++++++++++++++

    cubes[JEWELRY_STORE] = cubesphere(500.0, 1, False)
    m = IDENTITY
    m = translate(m, vec3(-9500.0, -300.0 + 2600.0, -2850.0))
    m = rotate(m, radians(-90.0), Y)
    m = scale(m, vec3(3.0, 2.1, 9.2))
    models[JEWELRY_STORE].append(m)
    scene.cube_buffers(JEWELRY_STORE)

    # JEWELRY_GROUND
    cubes[JEWELRY_GROUND] = cubesphere(500.0, 1, False)
    m = IDENTITY
    m = translate(m, vec3(-9500.0, -900.0 + 2600.0, -2850.0))  # oldZ = -2850 , I added 13150
    m = rotate(m, radians(-90.0), Y)
    m = scale(m, vec3(3.0, 0.005, 9.2))
    models[JEWELRY_GROUND].append(m)
    cubes[JEWELRY_GROUND] = cubes[JEWELRY_GROUND].reversed()
    scene.cube_buffers(JEWELRY_GROUND)

    # CIRCLE_LIGHT8:
    cylinders[CIRCLE_LIGHT8] = cylinder(80.0, 80.0, 10.0, 6, 1, False, 2)
    m = IDENTITY
    m = translate(m, vec3(-9500 + 320.0, 280.0 + 2600.0, -2900.0))
    models[CIRCLE_LIGHT8].append(m)
    m = translate(m, vec3(-1500.0, 0.0, 0.0))
    models[CIRCLE_LIGHT8].append(m)
    m = translate(m, vec3(3000.0, 0.0, 0.0))
    models[CIRCLE_LIGHT8].append(m)
    scene.cylinder_buffers(CIRCLE_LIGHT8)

    # DISPLAY_BASE:
    cubes[DISPLAY_BASE] = cubesphere(400.0, 1, True)
    m = IDENTITY
    m = translate(m, vec3(-9900.0, -700.0 + 2600.0, -2300.0))
    m = scale(m, vec3(9.5, 0.8, 1.0))
    models[DISPLAY_BASE].append(m)
    m = IDENTITY
    m = translate(m, vec3(-9900.0, -280.0 + 2600.0, -2300.0))
    m = scale(m, vec3(9.5, 0.1, 1.0))
    models[DISPLAY_BASE].append(m)
    m = IDENTITY
    m = translate(m, vec3(-9900.0, -700.0 + 2600.0, -3500.0))
    m = scale(m, vec3(9.5, 0.8, 1.0))
    models[DISPLAY_BASE].append(m)
    scene.cube_buffers(DISPLAY_BASE)

    # DISPLAY_VIEW:
    cubes[DISPLAY_VIEW] = cubesphere(400.0, 1, True)
    m = IDENTITY
    m = translate(m, vec3(-9900.0, -400.0 + 2600.0, -2300.0))
    m = scale(m, vec3(9.5, 0.4, 1.0))
    models[DISPLAY_VIEW].append(m)
    m = IDENTITY
    m = translate(m, vec3(-9900.0, -100.0 + 2600.0, -2300.0))
    m = scale(m, vec3(9.5, 0.6, 1.0))
    models[DISPLAY_VIEW].append(m)
    m = IDENTITY
    m = translate(m, vec3(-9900.0, -400.0 + 2600.0, -3500.0))
    m = scale(m, vec3(9.5, 0.4, 1.0))
    models[DISPLAY_VIEW].append(m)
    scene.cube_buffers(DISPLAY_VIEW)

    # CASHIER8:
    cubes[CASHIER8] = cubesphere(200.0, 1, True)
    m = IDENTITY
    m = translate(m, vec3(-7150.0, -710.0 + 2600.0, -3050.0))
    m = scale(m, vec3(1.0, 1.4, 3.0))
    models[CASHIER8].append(m)
    scene.cube_buffers(CASHIER8)

    # SCREEN:
    cubes[SCREEN] = cubesphere(50.0, 1, True)
    m = IDENTITY
    m = translate(m, vec3(-7150.0, -460.0 + 2600.0, -3050.0))
    m = rotate(m, radians(189.0), Y)
    m = scale(m, vec3(0.1, 1.6, 2.8))
    models[SCREEN].append(m)
    m = translate(m, vec3(0.0, -35.0, 0.0))
    m = scale(m, vec3(2.0, 0.6, 0.2))
    models[SCREEN].append(m)
    scene.cube_buffers(SCREEN)

    # JEW1:
    toruses[JEW1] = torus(30.0 * 1.0, 30.0 * 0.2, 36, 4, True, 2)
    m = IDENTITY
    m = translate(m, vec3(-12000.0, -490.0 + 2600.0, -2210.0))
    models[JEW1].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW1].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW1].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW1].append(m)
    m = translate(m, vec3(700.0, 0.0, 0.0))
    models[JEW1].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW1].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW1].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW1].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW1].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW1].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW1].append(m)
    scene.torus_buffers(JEW1)

    # JEW2:
    toruses[JEW2] = torus(30.0 * 1.0, 30.0 * 0.2, 23, 4, False, 2)
    m = IDENTITY
    m = translate(m, vec3(-12000.0, -490.0 + 2600.0, -2410.0))
    models[JEW2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW2].append(m)
    m = translate(m, vec3(700.0, 0.0, 0.0))
    models[JEW2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW2].append(m)
    scene.torus_buffers(JEW2)

    # JEW3:
    toruses[JEW3] = torus(10.0 * 1.0, 10.0 * 0.2, 10, 9, True, 3)
    m = IDENTITY
    m = translate(m, vec3(-11600.0, -490.0 + 2600.0, -2210.0))
    models[JEW3].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW3].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW3].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW3].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW3].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW3].append(m)
    m = translate(m, vec3(1000.0, 0.0, 0.0))
    models[JEW3].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW3].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW3].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW3].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW3].append(m)
    scene.torus_buffers(JEW3)

    # STONE:
    cylinders[STONE] = cylinder(4.3 * 1.2, 4.3 * 0.6, 1.5, 6, 11, False, 2)
    m = IDENTITY
    m = translate(m, vec3(-11600.0, -477.0 + 2600.0, -2410.0))
    models[STONE].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE].append(m)
    m = translate(m, vec3(1000.0, 0.0, 0.0))
    models[STONE].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE].append(m)
    scene.cylinder_buffers(STONE)

    # JEW4:
    toruses[JEW4] = torus(10.0 * 1.0, 10.0 * 0.2, 10, 9, False, 3)
    m = IDENTITY
    m = translate(m, vec3(-11600.0, -490.0 + 2600.0, -2410.0))
    models[JEW4].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW4].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW4].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW4].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW4].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW4].append(m)
    m = translate(m, vec3(1000.0, 0.0, 0.0))
    models[JEW4].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW4].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW4].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW4].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW4].append(m)
    scene.torus_buffers(JEW4)

    # STONE2:
    cylinders[STONE2] = cylinder(4.2 * 0.3, 4.0 * 0.55, 1.7, 6, 11, False, 2)
    m = IDENTITY
    m = translate(m, vec3(-11600.0, -477.0 + 2600.0, -2210.0))
    models[STONE2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE2].append(m)
    m = translate(m, vec3(1000.0, 0.0, 0.0))
    models[STONE2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE2].append(m)
    scene.cylinder_buffers(STONE2)

    # JEW5:
    toruses[JEW5] = torus(5.0 * 1.0, 5.0 * 0.7, 14, 5, True, 2)
    m = IDENTITY
    m = translate(m, vec3(-9500.0, -477.0 + 2600.0, -2210.0))
    m = scale(m, vec3(1.0, 1.0, 2.0))
    models[JEW5].append(m)
    m = translate(m, vec3(20.0, 0.0, 0.0))
    models[JEW5].append(m)
    for _ in range(0, 5):
        m = translate(m, vec3(80.0, 0.0, 0.0))
        models[JEW5].append(m)
        m = translate(m, vec3(20.0, 0.0, 0.0))
        models[JEW5].append(m)
    scene.torus_buffers(JEW5)

    # JEW6:
    toruses[JEW6] = torus(5.0 * 1.0, 5.0 * 0.7, 14, 5, True, 2)
    m = IDENTITY
    m = translate(m, vec3(-9500.0, -477.0 + 2600.0, -2410.0))
    models[JEW6].append(m)
    m = translate(m, vec3(20.0, 0.0, 0.0))
    models[JEW6].append(m)
    for _ in range(0, 5):
        m = translate(m, vec3(80.0, 0.0, 0.0))
        models[JEW6].append(m)
        m = translate(m, vec3(20.0, 0.0, 0.0))
        models[JEW6].append(m)
    scene.torus_buffers(JEW6)

    # JEW7:
    toruses[JEW7] = torus(5.0 * 0.01, 5.0 * 0.9, 3, 3, True, 2)
    m = IDENTITY
    m = translate(m, vec3(-9000.0, -477.0 + 2600.0, -2210.0))
    m = scale(m, vec3(1.0, 1.0, 2.0))
    models[JEW7].append(m)
    m = translate(m, vec3(20.0, 0.0, 0.0))
    models[JEW7].append(m)
    for _ in range(0, 5):
        m = translate(m, vec3(80.0, 0.0, 0.0))
        models[JEW7].append(m)
        m = translate(m, vec3(20.0, 0.0, 0.0))
        models[JEW7].append(m)
    scene.torus_buffers(JEW7)

    # JEW8:
    toruses[JEW8] = torus(13.0 * 0.01, 13.0 * 0.3, 11, 5, True, 2)
    m = IDENTITY
    m = translate(m, vec3(-9000.0, -477.0 + 2600.0, -2410.0))
    models[JEW8].append(m)
    m = translate(m, vec3(20.0, 0.0, 0.0))
    models[JEW8].append(m)
    for _ in range(0, 5):
        m = translate(m, vec3(80.0, 0.0, 0.0))
        models[JEW8].append(m)
        m = translate(m, vec3(20.0, 0.0, 0.0))
        models[JEW8].append(m)
    scene.torus_buffers(JEW8)

    cones[JEW9] = cone(60.0 * 1.5, 60.0 * 1.2, 4, 1, False, 2)
    m = IDENTITY
    m = translate(m, vec3(-8300.0, -440.0 + 2600.0, -2210.0))
    models[JEW9].append(m)
    scene.cone_buffers(JEW9)

    cylinders[JEW10] = cylinder(10.0 * 1.0, 10.0 * 1.0, 10.0 * 0.2, 36, 1, True, 2)
    m = IDENTITY
    m = translate(m, vec3(-8100.0, -480.0 + 2600.0, -2210.0))
    models[JEW10].append(m)
    for _ in range(0, 7):
        m = translate(m, vec3(50.0, 0.0, 0.0))
        models[JEW10].append(m)
    scene.cylinder_buffers(JEW10)

    cylinders[JEW11] = cylinder(10.0 * 1.0, 10.0 * 1.0, 10.0 * 0.2, 36, 1, True, 2)
    m = IDENTITY
    m = translate(m, vec3(-8100.0, -480.0 + 2600.0, -2410.0))
    for _ in range(0, 8):
        models[JEW11].append(m)
        m = translate(m, vec3(50.0, 0.0, 0.0))
    scene.cylinder_buffers(JEW11)

    # second display:
    # JEW1:
    toruses[JEW1] = torus(30.0 * 1.0, 30.0 * 0.2, 36, 4, True, 2)
    m = IDENTITY
    m = translate(m, vec3(-12000.0, -490.0 + 2600.0, -2210.0 - 1200.0))
    models[JEW1].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW1].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW1].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW1].append(m)
    m = translate(m, vec3(700.0, 0.0, 0.0))
    models[JEW1].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW1].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW1].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW1].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW1].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW1].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW1].append(m)
    scene.torus_buffers(JEW1)

    # JEW2:
    toruses[JEW2] = torus(30.0 * 1.0, 30.0 * 0.2, 23, 4, False, 2)
    m = IDENTITY
    m = translate(m, vec3(-12000.0, -490.0 + 2600.0, -2410.0 - 1200.0))
    models[JEW2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW2].append(m)
    m = translate(m, vec3(700.0, 0.0, 0.0))
    models[JEW2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW2].append(m)
    scene.torus_buffers(JEW2)

    # JEW3:
    toruses[JEW3] = torus(10.0 * 1.0, 10.0 * 0.2, 10, 9, True, 3)
    m = IDENTITY
    m = translate(m, vec3(-11600.0, -490.0 + 2600.0, -2210.0 - 1200.0))
    models[JEW3].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW3].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW3].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW3].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW3].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW3].append(m)
    m = translate(m, vec3(1000.0, 0.0, 0.0))
    models[JEW3].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW3].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW3].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW3].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW3].append(m)
    scene.torus_buffers(JEW3)

    # STONE:
    cylinders[STONE] = cylinder(4.3 * 1.2, 4.3 * 0.6, 1.5, 6, 11, False, 2)
    m = IDENTITY
    m = translate(m, vec3(-11600.0, -477.0 + 2600.0, -2410.0 - 1200.0))
    models[STONE].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE].append(m)
    m = translate(m, vec3(1000.0, 0.0, 0.0))
    models[STONE].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE].append(m)
    scene.cylinder_buffers(STONE)

    # JEW4:
    toruses[JEW4] = torus(10.0 * 1.0, 10.0 * 0.2, 10, 9, False, 3)
    m = IDENTITY
    m = translate(m, vec3(-11600.0, -490.0 + 2600.0, -2410.0 - 1200.0))
    models[JEW4].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW4].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW4].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW4].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW4].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW4].append(m)
    m = translate(m, vec3(1000.0, 0.0, 0.0))
    models[JEW4].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW4].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW4].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW4].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[JEW4].append(m)
    scene.torus_buffers(JEW4)

    # STONE2:
    cylinders[STONE2] = cylinder(4.2 * 0.3, 4.0 * 0.55, 1.7, 6, 11, False, 2)
    m = IDENTITY
    m = translate(m, vec3(-11600.0, -477.0 + 2600.0, -2210.0 - 1200.0))
    models[STONE2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE2].append(m)
    m = translate(m, vec3(1000.0, 0.0, 0.0))
    models[STONE2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE2].append(m)
    m = translate(m, vec3(100.0, 0.0, 0.0))
    models[STONE2].append(m)
    scene.cylinder_buffers(STONE2)

    # JEW5:
    toruses[JEW5] = torus(5.0 * 1.0, 5.0 * 0.7, 14, 5, True, 2)
    m = IDENTITY
    m = translate(m, vec3(-9500.0, -477.0 + 2600.0, -2210.0 - 1200.0))
    m = scale(m, vec3(1.0, 1.0, 2.0))
    models[JEW5].append(m)
    m = translate(m, vec3(20.0, 0.0, 0.0))
    models[JEW5].append(m)
    for _ in range(0, 5):
        m = translate(m, vec3(80.0, 0.0, 0.0))
        models[JEW5].append(m)
        m = translate(m, vec3(20.0, 0.0, 0.0))
        models[JEW5].append(m)
    scene.torus_buffers(JEW5)

    # JEW6:
    toruses[JEW6] = torus(5.0 * 1.0, 5.0 * 0.7, 14, 5, True, 2)
    m = IDENTITY
    m = translate(m, vec3(-9500.0, -477.0 + 2600.0, -2410.0 - 1200.0))
    models[JEW6].append(m)
    m = translate(m, vec3(20.0, 0.0, 0.0))
    models[JEW6].append(m)
    for _ in range(0, 5):
        m = translate(m, vec3(80.0, 0.0, 0.0))
        models[JEW6].append(m)
        m = translate(m, vec3(20.0, 0.0, 0.0))
        models[JEW6].append(m)
    scene.torus_buffers(JEW6)

    # JEW7:
    toruses[JEW7] = torus(5.0 * 0.01, 5.0 * 0.9, 3, 3, True, 2)
    m = IDENTITY
    m = translate(m, vec3(-9000.0, -477.0 + 2600.0, -2210.0 - 1200.0))
    m = scale(m, vec3(1.0, 1.0, 2.0))
    models[JEW7].append(m)
    m = translate(m, vec3(20.0, 0.0, 0.0))
    models[JEW7].append(m)
    for _ in range(0, 5):
        m = translate(m, vec3(80.0, 0.0, 0.0))
        models[JEW7].append(m)
        m = translate(m, vec3(20.0, 0.0, 0.0))
        models[JEW7].append(m)
    scene.torus_buffers(JEW7)

    # JEW8:
    toruses[JEW8] = torus(13.0 * 0.01, 13.0 * 0.3, 11, 5, True, 2)
    m = IDENTITY
    m = translate(m, vec3(-9000.0, -477.0 + 2600.0, -2410.0 - 1200.0))
    models[JEW8].append(m)
    m = translate(m, vec3(20.0, 0.0, 0.0))
    models[JEW8].append(m)
    for _ in range(0, 5):
        m = translate(m, vec3(80.0, 0.0, 0.0))
        models[JEW8].append(m)
        m = translate(m, vec3(20.0, 0.0, 0.0))
        models[JEW8].append(m)
    scene.torus_buffers(JEW8)

    cones[JEW9] = cone(60.0 * 1.5, 60.0 * 1.2, 4, 1, False, 2)
    m = IDENTITY
    m = translate(m, vec3(-8300.0, -440.0 + 2600.0, -2210.0 - 1200.0))
    models[JEW9].append(m)
    scene.cone_buffers(JEW9)

    cylinders[JEW10] = cylinder(10.0 * 1.0, 10.0 * 1.0, 10.0 * 0.2, 36, 1, True, 2)
    m = IDENTITY
    m = translate(m, vec3(-8100.0, -480.0 + 2600.0, -2210.0 - 1200.0))
    models[JEW10].append(m)
    for _ in range(0, 7):
        m = translate(m, vec3(50.0, 0.0, 0.0))
        models[JEW10].append(m)
    scene.cylinder_buffers(JEW10)

    cylinders[JEW11] = cylinder(10.0 * 1.0, 10.0 * 1.0, 10.0 * 0.2, 36, 1, True, 2)
    m = IDENTITY
    m = translate(m, vec3(-8100.0, -480.0 + 2600.0, -2410.0 - 1200.0))
    for _ in range(0, 8):
        models[JEW11].append(m)
        m = translate(m, vec3(50.0, 0.0, 0.0))
    scene.cylinder_buffers(JEW11)

    # JEW12:
    toruses[JEW12] = torus(50.0 * 1.3, 50.0 * 0.15, 20, 16, True, 3)
    m = IDENTITY
    m = translate(m, vec3(-12000.0, -100.0 + 2600.0, -2210.0))
    m = rotate(m, radians(-20.0), X)
    m = scale(m, vec3(1.0, 1.7, 1.0))
    models[JEW12].append(m)
    for i in frange(700.0, 4000.0, 700.0):
        m = IDENTITY
        m = translate(m, vec3(-12000.0 + i, -100.0 + 2600.0, -2210.0))
        m = rotate(m, radians(-20.0), X)
        m = scale(m, vec3(1.0, 1.7, 1.0))
        models[JEW12].append(m)
    scene.torus_buffers(JEW12)

    # JEW13:
    toruses[JEW13] = torus(50.0 * 1.3, 50.0 * 0.15, 20, 16, False, 3)
    m = IDENTITY
    m = translate(m, vec3(-11600.0, -100.0 + 2600.0, -2210.0))
    m = rotate(m, radians(-20.0), X)
    m = scale(m, vec3(1.0, 1.7, 1.0))
    models[JEW13].append(m)
    for i in frange(700.0, 4000.0, 700.0):
        m = IDENTITY
        m = translate(m, vec3(-11600.0 + i, -100.0 + 2600.0, -2210.0))
        m = rotate(m, radians(-20.0), X)
        m = scale(m, vec3(1.0, 1.7, 1.0))
        models[JEW13].append(m)
    scene.torus_buffers(JEW13)

    # SHOP_BLOOR
    m = IDENTITY
    m = translate(m, vec3(-9780.0, -280.0 + 2600.0, -2000.0))
    m = scale(m, vec3(41.0, 9.8, 0.05))
    models[SHOP_BLOOR].append(m)
    m = IDENTITY
    m = translate(m, vec3(-7120.0, 50.0 + 2600.0, -2000.0))
    m = scale(m, vec3(4.4, 4.0, 0.05))
    models[SHOP_BLOOR].append(m)
    scene.cube_buffers(SHOP_BLOOR)
