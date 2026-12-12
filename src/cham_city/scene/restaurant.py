"""Scene area: restaurant (converted from Scene.cpp by tools/port_scene.py)."""

from __future__ import annotations

from pyglm.glm import radians, rotate, scale, translate, vec3

from ..geometry import cubesphere, cylinder, torus
from .builder import SceneBuilder
from .common import IDENTITY, X, Y
from .names import (
    CASHIER5,
    CHAIR,
    CHAIR_BASE,
    CYL_LIGHT,
    REST_GROUND,
    REST_ROOF,
    REST_WALL,
    SCREEN,
    TABLE,
    TRIA,
)


def build(scene: SceneBuilder) -> None:
    cubes, cylinders, toruses, models = scene.cubes, scene.cylinders, scene.toruses, scene.models
    # RESTAURANT:
    # GROUND FLOOR:::::::::::::::::::::

    # REST_ROOF:
    cylinders[REST_ROOF] = cylinder(1200 * 1.0, 1200 * 1.0, 50.0, 36, 1, True, 2)
    m = IDENTITY
    m = translate(m, vec3(4000.0, 350.0, -1150.0))
    m = rotate(m, radians(-220.0), Y)
    models[REST_ROOF].append(m)
    scene.cylinder_buffers(REST_ROOF)

    # TRIA:
    # ..tria bar:
    cylinders[TRIA] = cylinder(12.0, 12.0, 110.0, 36, 1, True, 2)
    m = IDENTITY
    m = translate(m, vec3(4000.0, 260.0, -1150.0))
    models[TRIA].append(m)
    m = translate(m, vec3(0.0, -70.0, 0.0))
    m = scale(m, vec3(30.0, 0.3, 30.0))
    models[TRIA].append(m)

    scene.cylinder_buffers(TRIA)

    # CYL_LIGHT:
    toruses[CYL_LIGHT] = torus(3.0 * 0.76, 3.0 * 0.1, 24, 18, True, 2)
    cur = m
    m = translate(m, vec3(-6.0, -250.0, -6.0))
    m = scale(m, vec3(1.0, 600.0, 1.0))
    models[CYL_LIGHT].append(m)
    m = translate(cur, vec3(-6.0, -250.0, 6.0))
    m = scale(m, vec3(1.0, 600.0, 1.0))
    models[CYL_LIGHT].append(m)
    m = translate(cur, vec3(6.0, -250.0, 6.0))
    m = scale(m, vec3(1.0, 600.0, 1.0))
    models[CYL_LIGHT].append(m)
    m = translate(cur, vec3(6.0, -250.0, -6.0))
    m = scale(m, vec3(1.0, 600.0, 1.0))
    models[CYL_LIGHT].append(m)
    m = translate(cur, vec3(0.0, -250.0, 0.0))
    m = scale(m, vec3(1.0, 600.0, 1.0))
    models[CYL_LIGHT].append(m)
    scene.torus_buffers(CYL_LIGHT)

    # REST_GROUND:
    cylinders[REST_GROUND] = cylinder(1200 * 1.0, 1200 * 1.0, 25.0, 40, 1, True, 2)
    m = IDENTITY
    m = translate(m, vec3(3900.0, -550.0, -1080.0))
    models[REST_GROUND].append(m)

    # STAIR:
    m = translate(m, vec3(-1170.0, -70.0, 120.0))
    m = rotate(m, radians(10.0), Y)
    m = scale(m, vec3(0.1, 4.0, 0.5))
    models[REST_GROUND].append(m)
    m = translate(m, vec3(-700.0, -20.0, 0.0))
    models[REST_GROUND].append(m)
    m = translate(m, vec3(-700.0, -20.0, 0.0))
    models[REST_GROUND].append(m)
    m = translate(m, vec3(-700.0, -20.0, 0.0))
    models[REST_GROUND].append(m)

    scene.cylinder_buffers(REST_GROUND)

    # REST_WALLs:
    cubes[REST_WALL] = cubesphere(1000.0, 1, True)
    m = IDENTITY
    m = translate(m, vec3(3500.0, -120.0, -180.0))
    m = rotate(m, radians(-15.0), Y)
    m = scale(m, vec3(1.3, 0.75, 0.1))
    models[REST_WALL].append(m)

    m = IDENTITY
    m = translate(m, vec3(2950.0, -120.0, -1780.0))
    m = rotate(m, radians(35.0), Y)
    m = scale(m, vec3(0.9, 0.75, 0.1))
    models[REST_WALL].append(m)
    scene.cube_buffers(REST_WALL)

    # CASHIER5:
    cubes[CASHIER5] = cubesphere(200.0, 1, True)
    m = IDENTITY
    m = translate(m, vec3(3300.0, -390.0, -580.0))
    m = rotate(m, radians(260.0), Y)
    m = scale(m, vec3(1.0, 1.2, 4.0))
    models[CASHIER5].append(m)
    scene.cube_buffers(CASHIER5)

    # SCREEN:
    m = IDENTITY
    m = translate(m, vec3(3250.0, -170.0, -580.0))
    m = rotate(m, radians(100.0), Y)
    m = scale(m, vec3(0.1, 1.6, 2.8))
    models[SCREEN].append(m)
    m = translate(m, vec3(0.0, -35.0, 0.0))
    m = scale(m, vec3(2.0, 0.6, 0.2))
    models[SCREEN].append(m)
    scene.cube_buffers(SCREEN)

    # TABLE:
    # table 1:
    cylinders[TABLE] = cylinder(200.0, 200.0, 15.0, 42, 1, True, 2)
    m = IDENTITY
    m = translate(m, vec3(4800.0, -360.0, -1050.0))
    m = rotate(m, radians(180.0), X)
    models[TABLE].append(m)
    m = IDENTITY
    m = translate(m, vec3(4800.0, -450.0, -1050.0))
    m = scale(m, vec3(0.4, 12.0, 0.4))
    models[TABLE].append(m)
    cur = m
    # Chair base:
    cylinders[CHAIR_BASE] = cylinder(200.0, 200.0, 15.0, 42, 1, True, 2)
    m = translate(m, vec3(0.0, 0.0, -600.0))
    m = scale(m, vec3(1.0, 0.6, 1.0))
    models[CHAIR_BASE].append(m)
    m = translate(cur, vec3(0.0, 0.0, 600.0))
    m = scale(m, vec3(1.0, 0.6, 1.0))
    models[CHAIR_BASE].append(m)
    # Chair 1:
    toruses[CHAIR] = torus(200.0 * 1.28, 200.0 * 1.0, 15, 14, True, 3)
    cur = m
    m = translate(m, vec3(0.0, 10.0, -1400.0))
    m = scale(m, vec3(0.4, 0.03, 0.4))
    models[CHAIR].append(m)
    m = translate(m, vec3(0.0, 0.0, 4000.0))
    models[CHAIR].append(m)

    # table 2:
    cylinders[TABLE] = cylinder(200.0, 200.0, 15.0, 42, 1, True, 2)
    m = IDENTITY
    m = translate(m, vec3(4500.0, -360.0, -1750.0))
    m = rotate(m, radians(180.0), X)
    models[TABLE].append(m)
    m = IDENTITY
    m = translate(m, vec3(4500.0, -450.0, -1750.0))
    m = scale(m, vec3(0.4, 12.0, 0.4))
    models[TABLE].append(m)
    cur = m
    m = translate(m, vec3(0.0, 0.0, -600.0))
    m = scale(m, vec3(1.0, 0.6, 1.0))
    models[CHAIR_BASE].append(m)
    m = translate(cur, vec3(0.0, 0.0, 600.0))
    m = scale(m, vec3(1.0, 0.6, 1.0))
    models[CHAIR_BASE].append(m)
    # Chair 2:
    cur = m
    m = translate(m, vec3(0.0, 10.0, -1400.0))
    m = scale(m, vec3(0.4, 0.03, 0.4))
    models[CHAIR].append(m)
    m = translate(m, vec3(0.0, 0.0, 4000.0))
    models[CHAIR].append(m)

    # table 3:
    cylinders[TABLE] = cylinder(200.0, 200.0, 15.0, 42, 1, True, 2)
    m = IDENTITY
    m = translate(m, vec3(3700.0, -360.0, -1850.0))
    m = rotate(m, radians(180.0), X)
    models[TABLE].append(m)
    m = IDENTITY
    m = translate(m, vec3(3700.0, -450.0, -1850.0))
    m = scale(m, vec3(0.4, 12.0, 0.4))
    models[TABLE].append(m)
    cur = m
    m = translate(m, vec3(0.0, 0.0, -600.0))
    m = scale(m, vec3(1.0, 0.6, 1.0))
    models[CHAIR_BASE].append(m)
    m = translate(cur, vec3(0.0, 0.0, 600.0))
    m = scale(m, vec3(1.0, 0.6, 1.0))
    models[CHAIR_BASE].append(m)
    # Chair 3:
    cur = m
    m = translate(m, vec3(0.0, 10.0, -1400.0))
    m = scale(m, vec3(0.4, 0.03, 0.4))
    models[CHAIR].append(m)
    m = translate(m, vec3(0.0, 0.0, 4000.0))
    models[CHAIR].append(m)

    # table 4:
    cylinders[TABLE] = cylinder(200.0, 200.0, 15.0, 42, 1, True, 2)
    m = IDENTITY
    m = translate(m, vec3(4000.0, -360.0, -1150.0))
    m = rotate(m, radians(180.0), X)
    models[TABLE].append(m)
    m = IDENTITY
    m = translate(m, vec3(4000.0, -450.0, -1150.0))
    m = scale(m, vec3(0.4, 12.0, 0.4))
    models[TABLE].append(m)
    cur = m
    m = translate(m, vec3(0.0, 0.0, -600.0))
    m = scale(m, vec3(1.0, 0.6, 1.0))
    models[CHAIR_BASE].append(m)
    m = translate(cur, vec3(0.0, 0.0, 600.0))
    m = scale(m, vec3(1.0, 0.6, 1.0))
    models[CHAIR_BASE].append(m)
    # Chair 4:
    cur = m
    m = translate(m, vec3(0.0, 10.0, -1400.0))
    m = scale(m, vec3(0.4, 0.03, 0.4))
    models[CHAIR].append(m)
    m = translate(m, vec3(0.0, 0.0, 4000.0))
    models[CHAIR].append(m)
    # ---------------------------------------------------------------------------------------------

    # First FLOOR:::::::::::::::::::::

    # REST_ROOF:
    cylinders[REST_ROOF] = cylinder(1200 * 1.0, 1200 * 1.0, 50.0, 36, 1, True, 2)
    m = IDENTITY
    m = translate(m, vec3(4000.0, 350.0 + 1300.0, -1150.0))
    m = rotate(m, radians(-220.0), Y)
    models[REST_ROOF].append(m)
    scene.cylinder_buffers(REST_ROOF)

    # TRIA:
    # ..tria bar:
    cylinders[TRIA] = cylinder(12.0, 12.0, 110.0, 36, 1, True, 2)
    m = IDENTITY
    m = translate(m, vec3(4000.0, 260.0 + 1300.0, -1150.0))
    models[TRIA].append(m)
    m = translate(m, vec3(0.0, -70.0, 0.0))
    m = scale(m, vec3(30.0, 0.3, 30.0))
    models[TRIA].append(m)

    scene.cylinder_buffers(TRIA)

    # CYL_LIGHT:
    toruses[CYL_LIGHT] = torus(3.0 * 0.76, 3.0 * 0.1, 24, 18, True, 2)
    cur = m
    m = translate(m, vec3(-6.0, -250.0, -6.0))
    m = scale(m, vec3(1.0, 600.0, 1.0))
    models[CYL_LIGHT].append(m)
    m = translate(cur, vec3(-6.0, -250.0, 6.0))
    m = scale(m, vec3(1.0, 600.0, 1.0))
    models[CYL_LIGHT].append(m)
    m = translate(cur, vec3(6.0, -250.0, 6.0))
    m = scale(m, vec3(1.0, 600.0, 1.0))
    models[CYL_LIGHT].append(m)
    m = translate(cur, vec3(6.0, -250.0, -6.0))
    m = scale(m, vec3(1.0, 600.0, 1.0))
    models[CYL_LIGHT].append(m)
    m = translate(cur, vec3(0.0, -250.0, 0.0))
    m = scale(m, vec3(1.0, 600.0, 1.0))
    models[CYL_LIGHT].append(m)
    scene.torus_buffers(CYL_LIGHT)

    # REST_GROUND:
    cylinders[REST_GROUND] = cylinder(1200 * 1.0, 1200 * 1.0, 25.0, 40, 1, True, 2)
    m = IDENTITY
    m = translate(m, vec3(3900.0, -550.0 + 1300.0, -1080.0))
    models[REST_GROUND].append(m)

    # STAIR:
    m = translate(m, vec3(-1170.0, -70.0, 120.0))
    m = rotate(m, radians(10.0), Y)
    m = scale(m, vec3(0.1, 4.0, 0.5))
    models[REST_GROUND].append(m)
    m = translate(m, vec3(-700.0, -20.0, 0.0))
    models[REST_GROUND].append(m)
    m = translate(m, vec3(-700.0, -20.0, 0.0))
    models[REST_GROUND].append(m)
    m = translate(m, vec3(-700.0, -20.0, 0.0))
    models[REST_GROUND].append(m)

    scene.cylinder_buffers(REST_GROUND)

    # REST_WALLs:
    cubes[REST_WALL] = cubesphere(1000.0, 1, True)
    m = IDENTITY
    m = translate(m, vec3(3500.0, -120.0 + 1300.0, -180.0))
    m = rotate(m, radians(-15.0), Y)
    m = scale(m, vec3(1.3, 0.75, 0.1))
    models[REST_WALL].append(m)

    m = IDENTITY
    m = translate(m, vec3(2950.0, -120.0 + 1300.0, -1780.0))
    m = rotate(m, radians(35.0), Y)
    m = scale(m, vec3(0.9, 0.75, 0.1))
    models[REST_WALL].append(m)
    scene.cube_buffers(REST_WALL)

    # CASHIER5:
    cubes[CASHIER5] = cubesphere(200.0, 1, True)
    m = IDENTITY
    m = translate(m, vec3(3300.0, -390.0 + 1300.0, -580.0))
    m = rotate(m, radians(260.0), Y)
    m = scale(m, vec3(1.0, 1.2, 4.0))
    models[CASHIER5].append(m)
    scene.cube_buffers(CASHIER5)

    # SCREEN:
    m = IDENTITY
    m = translate(m, vec3(3250.0, -170.0 + 1300.0, -580.0))
    m = rotate(m, radians(100.0), Y)
    m = scale(m, vec3(0.1, 1.6, 2.8))
    models[SCREEN].append(m)
    m = translate(m, vec3(0.0, -35.0, 0.0))
    m = scale(m, vec3(2.0, 0.6, 0.2))
    models[SCREEN].append(m)
    scene.cube_buffers(SCREEN)

    # TABLE:
    # table 1:
    cylinders[TABLE] = cylinder(200.0, 200.0, 15.0, 42, 1, True, 2)
    m = IDENTITY
    m = translate(m, vec3(4800.0, -360.0 + 1300.0, -1050.0))
    m = rotate(m, radians(180.0), X)
    models[TABLE].append(m)
    m = IDENTITY
    m = translate(m, vec3(4800.0, -450.0 + 1300.0, -1050.0))
    m = scale(m, vec3(0.4, 12.0, 0.4))
    models[TABLE].append(m)
    cur = m
    # Chair base:
    cylinders[CHAIR_BASE] = cylinder(200.0, 200.0, 15.0, 42, 1, True, 2)
    m = translate(m, vec3(0.0, 0.0, -600.0))
    m = scale(m, vec3(1.0, 0.6, 1.0))
    models[CHAIR_BASE].append(m)
    m = translate(cur, vec3(0.0, 0.0, 600.0))
    m = scale(m, vec3(1.0, 0.6, 1.0))
    models[CHAIR_BASE].append(m)
    # Chair 1:
    toruses[CHAIR] = torus(200.0 * 1.28, 200.0 * 1.0, 15, 14, True, 3)
    cur = m
    m = translate(m, vec3(0.0, 10.0, -1400.0))
    m = scale(m, vec3(0.4, 0.03, 0.4))
    models[CHAIR].append(m)
    m = translate(m, vec3(0.0, 0.0, 4000.0))
    models[CHAIR].append(m)

    # table 2:
    cylinders[TABLE] = cylinder(200.0, 200.0, 15.0, 42, 1, True, 2)
    m = IDENTITY
    m = translate(m, vec3(4500.0, -360.0 + 1300.0, -1750.0))
    m = rotate(m, radians(180.0), X)
    models[TABLE].append(m)
    m = IDENTITY
    m = translate(m, vec3(4500.0, -450.0 + 1300.0, -1750.0))
    m = scale(m, vec3(0.4, 12.0, 0.4))
    models[TABLE].append(m)
    cur = m
    m = translate(m, vec3(0.0, 0.0, -600.0))
    m = scale(m, vec3(1.0, 0.6, 1.0))
    models[CHAIR_BASE].append(m)
    m = translate(cur, vec3(0.0, 0.0, 600.0))
    m = scale(m, vec3(1.0, 0.6, 1.0))
    models[CHAIR_BASE].append(m)
    # Chair 2:
    cur = m
    m = translate(m, vec3(0.0, 10.0, -1400.0))
    m = scale(m, vec3(0.4, 0.03, 0.4))
    models[CHAIR].append(m)
    m = translate(m, vec3(0.0, 0.0, 4000.0))
    models[CHAIR].append(m)

    # table 3:
    cylinders[TABLE] = cylinder(200.0, 200.0, 15.0, 42, 1, True, 2)
    m = IDENTITY
    m = translate(m, vec3(3700.0, -360.0 + 1300.0, -1850.0))
    m = rotate(m, radians(180.0), X)
    models[TABLE].append(m)
    m = IDENTITY
    m = translate(m, vec3(3700.0, -450.0 + 1300.0, -1850.0))
    m = scale(m, vec3(0.4, 12.0, 0.4))
    models[TABLE].append(m)
    cur = m
    m = translate(m, vec3(0.0, 0.0, -600.0))
    m = scale(m, vec3(1.0, 0.6, 1.0))
    models[CHAIR_BASE].append(m)
    m = translate(cur, vec3(0.0, 0.0, 600.0))
    m = scale(m, vec3(1.0, 0.6, 1.0))
    models[CHAIR_BASE].append(m)
    # Chair 3:
    cur = m
    m = translate(m, vec3(0.0, 10.0, -1400.0))
    m = scale(m, vec3(0.4, 0.03, 0.4))
    models[CHAIR].append(m)
    m = translate(m, vec3(0.0, 0.0, 4000.0))
    models[CHAIR].append(m)

    # table 4:
    cylinders[TABLE] = cylinder(200.0, 200.0, 15.0, 42, 1, True, 2)
    m = IDENTITY
    m = translate(m, vec3(4000.0, -360.0 + 1300.0, -1150.0))
    m = rotate(m, radians(180.0), X)
    models[TABLE].append(m)
    m = IDENTITY
    m = translate(m, vec3(4000.0, -450.0 + 1300.0, -1150.0))
    m = scale(m, vec3(0.4, 12.0, 0.4))
    models[TABLE].append(m)
    cur = m
    m = translate(m, vec3(0.0, 0.0, -600.0))
    m = scale(m, vec3(1.0, 0.6, 1.0))
    models[CHAIR_BASE].append(m)
    m = translate(cur, vec3(0.0, 0.0, 600.0))
    m = scale(m, vec3(1.0, 0.6, 1.0))
    models[CHAIR_BASE].append(m)
    # Chair 4:
    cur = m
    m = translate(m, vec3(0.0, 10.0, -1400.0))
    m = scale(m, vec3(0.4, 0.03, 0.4))
    models[CHAIR].append(m)
    m = translate(m, vec3(0.0, 0.0, 4000.0))
    models[CHAIR].append(m)
    # ---------------------------------------------------------------------------------------------

    # Second FLOOR:::::::::::::::::::::

    # REST_ROOF:
    cylinders[REST_ROOF] = cylinder(1200 * 1.0, 1200 * 1.0, 50.0, 36, 1, True, 2)
    m = IDENTITY
    m = translate(m, vec3(4000.0, 350.0 + 2600.0, -1150.0))
    m = rotate(m, radians(-220.0), Y)
    models[REST_ROOF].append(m)
    scene.cylinder_buffers(REST_ROOF)

    # TRIA:
    # ..tria bar:
    cylinders[TRIA] = cylinder(12.0, 12.0, 110.0, 36, 1, True, 2)
    m = IDENTITY
    m = translate(m, vec3(4000.0, 260.0 + 2600.0, -1150.0))
    models[TRIA].append(m)
    m = translate(m, vec3(0.0, -70.0, 0.0))
    m = scale(m, vec3(30.0, 0.3, 30.0))
    models[TRIA].append(m)

    scene.cylinder_buffers(TRIA)

    # CYL_LIGHT:
    toruses[CYL_LIGHT] = torus(3.0 * 0.76, 3.0 * 0.1, 24, 18, True, 2)
    cur = m
    m = translate(m, vec3(-6.0, -250.0, -6.0))
    m = scale(m, vec3(1.0, 600.0, 1.0))
    models[CYL_LIGHT].append(m)
    m = translate(cur, vec3(-6.0, -250.0, 6.0))
    m = scale(m, vec3(1.0, 600.0, 1.0))
    models[CYL_LIGHT].append(m)
    m = translate(cur, vec3(6.0, -250.0, 6.0))
    m = scale(m, vec3(1.0, 600.0, 1.0))
    models[CYL_LIGHT].append(m)
    m = translate(cur, vec3(6.0, -250.0, -6.0))
    m = scale(m, vec3(1.0, 600.0, 1.0))
    models[CYL_LIGHT].append(m)
    m = translate(cur, vec3(0.0, -250.0, 0.0))
    m = scale(m, vec3(1.0, 600.0, 1.0))
    models[CYL_LIGHT].append(m)
    scene.torus_buffers(CYL_LIGHT)

    # REST_GROUND:
    cylinders[REST_GROUND] = cylinder(1200 * 1.0, 1200 * 1.0, 25.0, 40, 1, True, 2)
    m = IDENTITY
    m = translate(m, vec3(3900.0, -550.0 + 2600.0, -1080.0))
    models[REST_GROUND].append(m)

    # STAIR:
    m = translate(m, vec3(-1170.0, -70.0, 120.0))
    m = rotate(m, radians(10.0), Y)
    m = scale(m, vec3(0.1, 4.0, 0.5))
    models[REST_GROUND].append(m)
    m = translate(m, vec3(-700.0, -20.0, 0.0))
    models[REST_GROUND].append(m)
    m = translate(m, vec3(-700.0, -20.0, 0.0))
    models[REST_GROUND].append(m)
    m = translate(m, vec3(-700.0, -20.0, 0.0))
    models[REST_GROUND].append(m)

    scene.cylinder_buffers(REST_GROUND)

    # REST_WALLs:
    cubes[REST_WALL] = cubesphere(1000.0, 1, True)
    m = IDENTITY
    m = translate(m, vec3(3500.0, -120.0 + 2600.0, -180.0))
    m = rotate(m, radians(-15.0), Y)
    m = scale(m, vec3(1.3, 0.75, 0.1))
    models[REST_WALL].append(m)

    m = IDENTITY
    m = translate(m, vec3(2950.0, -120.0 + 2600.0, -1780.0))
    m = rotate(m, radians(35.0), Y)
    m = scale(m, vec3(0.9, 0.75, 0.1))
    models[REST_WALL].append(m)
    scene.cube_buffers(REST_WALL)

    # CASHIER5:
    cubes[CASHIER5] = cubesphere(200.0, 1, True)
    m = IDENTITY
    m = translate(m, vec3(3300.0, -390.0 + 2600.0, -580.0))
    m = rotate(m, radians(260.0), Y)
    m = scale(m, vec3(1.0, 1.2, 4.0))
    models[CASHIER5].append(m)
    scene.cube_buffers(CASHIER5)

    # SCREEN:
    m = IDENTITY
    m = translate(m, vec3(3250.0, -170.0 + 2600.0, -580.0))
    m = rotate(m, radians(100.0), Y)
    m = scale(m, vec3(0.1, 1.6, 2.8))
    models[SCREEN].append(m)
    m = translate(m, vec3(0.0, -35.0, 0.0))
    m = scale(m, vec3(2.0, 0.6, 0.2))
    models[SCREEN].append(m)
    scene.cube_buffers(SCREEN)

    # TABLE:
    # table 1:
    cylinders[TABLE] = cylinder(200.0, 200.0, 15.0, 42, 1, True, 2)
    m = IDENTITY
    m = translate(m, vec3(4800.0, -360.0 + 2600.0, -1050.0))
    m = rotate(m, radians(180.0), X)
    models[TABLE].append(m)
    m = IDENTITY
    m = translate(m, vec3(4800.0, -450.0 + 2600.0, -1050.0))
    m = scale(m, vec3(0.4, 12.0, 0.4))
    models[TABLE].append(m)
    cur = m
    # Chair base:
    cylinders[CHAIR_BASE] = cylinder(200.0, 200.0, 15.0, 42, 1, True, 2)
    m = translate(m, vec3(0.0, 0.0, -600.0))
    m = scale(m, vec3(1.0, 0.6, 1.0))
    models[CHAIR_BASE].append(m)
    m = translate(cur, vec3(0.0, 0.0, 600.0))
    m = scale(m, vec3(1.0, 0.6, 1.0))
    models[CHAIR_BASE].append(m)
    # Chair 1:
    toruses[CHAIR] = torus(200.0 * 1.28, 200.0 * 1.0, 15, 14, True, 3)
    cur = m
    m = translate(m, vec3(0.0, 10.0, -1400.0))
    m = scale(m, vec3(0.4, 0.03, 0.4))
    models[CHAIR].append(m)
    m = translate(m, vec3(0.0, 0.0, 4000.0))
    models[CHAIR].append(m)

    # table 2:
    cylinders[TABLE] = cylinder(200.0, 200.0, 15.0, 42, 1, True, 2)
    m = IDENTITY
    m = translate(m, vec3(4500.0, -360.0 + 2600.0, -1750.0))
    m = rotate(m, radians(180.0), X)
    models[TABLE].append(m)
    m = IDENTITY
    m = translate(m, vec3(4500.0, -450.0 + 2600.0, -1750.0))
    m = scale(m, vec3(0.4, 12.0, 0.4))
    models[TABLE].append(m)
    cur = m
    m = translate(m, vec3(0.0, 0.0, -600.0))
    m = scale(m, vec3(1.0, 0.6, 1.0))
    models[CHAIR_BASE].append(m)
    m = translate(cur, vec3(0.0, 0.0, 600.0))
    m = scale(m, vec3(1.0, 0.6, 1.0))
    models[CHAIR_BASE].append(m)
    # Chair 2:
    cur = m
    m = translate(m, vec3(0.0, 10.0, -1400.0))
    m = scale(m, vec3(0.4, 0.03, 0.4))
    models[CHAIR].append(m)
    m = translate(m, vec3(0.0, 0.0, 4000.0))
    models[CHAIR].append(m)

    # table 3:
    cylinders[TABLE] = cylinder(200.0, 200.0, 15.0, 42, 1, True, 2)
    m = IDENTITY
    m = translate(m, vec3(3700.0, -360.0 + 2600.0, -1850.0))
    m = rotate(m, radians(180.0), X)
    models[TABLE].append(m)
    m = IDENTITY
    m = translate(m, vec3(3700.0, -450.0 + 2600.0, -1850.0))
    m = scale(m, vec3(0.4, 12.0, 0.4))
    models[TABLE].append(m)
    cur = m
    m = translate(m, vec3(0.0, 0.0, -600.0))
    m = scale(m, vec3(1.0, 0.6, 1.0))
    models[CHAIR_BASE].append(m)
    m = translate(cur, vec3(0.0, 0.0, 600.0))
    m = scale(m, vec3(1.0, 0.6, 1.0))
    models[CHAIR_BASE].append(m)
    # Chair 3:
    cur = m
    m = translate(m, vec3(0.0, 10.0, -1400.0))
    m = scale(m, vec3(0.4, 0.03, 0.4))
    models[CHAIR].append(m)
    m = translate(m, vec3(0.0, 0.0, 4000.0))
    models[CHAIR].append(m)

    # table 4:
    cylinders[TABLE] = cylinder(200.0, 200.0, 15.0, 42, 1, True, 2)
    m = IDENTITY
    m = translate(m, vec3(4000.0, -360.0 + 2600.0, -1150.0))
    m = rotate(m, radians(180.0), X)
    models[TABLE].append(m)
    m = IDENTITY
    m = translate(m, vec3(4000.0, -450.0 + 2600.0, -1150.0))
    m = scale(m, vec3(0.4, 12.0, 0.4))
    models[TABLE].append(m)
    cur = m
    m = translate(m, vec3(0.0, 0.0, -600.0))
    m = scale(m, vec3(1.0, 0.6, 1.0))
    models[CHAIR_BASE].append(m)
    m = translate(cur, vec3(0.0, 0.0, 600.0))
    m = scale(m, vec3(1.0, 0.6, 1.0))
    models[CHAIR_BASE].append(m)
    # Chair 4:
    cur = m
    m = translate(m, vec3(0.0, 10.0, -1400.0))
    m = scale(m, vec3(0.4, 0.03, 0.4))
    models[CHAIR].append(m)
    m = translate(m, vec3(0.0, 0.0, 4000.0))
    models[CHAIR].append(m)
    # ---------------------------------------------------------------------------------------------

    scene.cylinder_buffers(TABLE)
    scene.cylinder_buffers(CHAIR_BASE)
    scene.torus_buffers(CHAIR)
