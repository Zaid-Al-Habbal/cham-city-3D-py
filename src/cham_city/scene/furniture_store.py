"""Scene area: furniture store (converted from Scene.cpp by tools/port_scene.py)."""

from __future__ import annotations

from pyglm.glm import radians, rotate, scale, translate, vec3

from ..geometry import cubesphere, cylinder
from .builder import SceneBuilder
from .common import IDENTITY, X, Y, Z
from .names import (
    BED,
    CABINET1,
    CASHIER6,
    CIRCLE_LIGHT6,
    COUCH2,
    FURN_GROUND,
    FURN_STORE,
    SCREEN,
    SHOP_BLOOR,
    SOFA,
    SOFA1,
    SOFA2,
    TABLE2,
    TABLE3,
    TABLE4,
    TABLE5,
)


def build(scene: SceneBuilder) -> None:
    cubes, cylinders, models = scene.cubes, scene.cylinders, scene.models
    # ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    # FURN_STORE:
    # GROUND FLOOR:::::::::::::::::::::::::::::::::::::::
    cubes[FURN_STORE] = cubesphere(500.0, 1, False)
    m = IDENTITY
    m = translate(m, vec3(3800.0, -300.0, 4100.0))  # oldZ = -2850 , I added 13150
    m = rotate(m, radians(180.0), Y)
    m = scale(m, vec3(4.5, 2.1, 13.7))
    models[FURN_STORE].append(m)
    cubes[FURN_STORE] = cubes[FURN_STORE].reversed()
    scene.cube_buffers(FURN_STORE)

    # FURN_GROUND
    cubes[FURN_GROUND] = cubesphere(500.0, 1, False)
    m = IDENTITY
    m = translate(m, vec3(3800.0, -900.0, 4100.0))  # oldZ = -2850 , I added 13150
    m = rotate(m, radians(180.0), Y)
    m = scale(m, vec3(4.5, 0.005, 13.7))
    models[FURN_GROUND].append(m)
    # cubes[FURN_GROUND].reverseNormals();
    scene.cube_buffers(FURN_GROUND)

    # CIRCLE_LIGHT6:
    cylinders[CIRCLE_LIGHT6] = cylinder(60.0, 60.0, 10.0, 36, 1, True, 2)
    m = IDENTITY
    m = translate(m, vec3(3800.0, 230.0, 1700.0))
    m = scale(m, vec3(3.0, 3.0, 3.0))
    models[CIRCLE_LIGHT6].append(m)
    for _ in range(0, 3):
        m = translate(m, vec3(0.0, 0.0, 500.0))
        models[CIRCLE_LIGHT6].append(m)
    scene.cylinder_buffers(CIRCLE_LIGHT6)

    # BED:
    scene.load_model(BED, "bed")
    m = IDENTITY
    m = translate(m, vec3(4600.0, -900.0, 700.0))
    m = rotate(m, radians(-90.0), X)
    m = scale(m, vec3(500.0, 500.0, 500.0))
    models[BED].append(m)
    scene.model_buffers(BED)

    # SOFA1:
    scene.load_model(SOFA1, "sofa1")
    m = IDENTITY
    m = translate(m, vec3(4600.0, -750.0, 1700.0))
    m = rotate(m, radians(-90.0), X)
    m = scale(m, vec3(300.0, 300.0, 300.0))
    models[SOFA1].append(m)
    m = IDENTITY
    m = translate(m, vec3(4600.0, -750.0, 2300.0))
    m = rotate(m, radians(-90.0), X)
    m = scale(m, vec3(300.0, 300.0, 300.0))
    models[SOFA1].append(m)
    scene.model_buffers(SOFA1)

    # SOFA2:
    scene.load_model(SOFA2, "sofa2")
    m = IDENTITY
    m = translate(m, vec3(4600.0, -590.0, 3100.0))
    m = rotate(m, radians(-90.0), Y)
    m = scale(m, vec3(500.0, 500.0, 500.0))
    models[SOFA2].append(m)
    m = IDENTITY
    m = translate(m, vec3(4600.0, -590.0, 4100.0))
    m = rotate(m, radians(-90.0), Y)
    m = scale(m, vec3(500.0, 500.0, 500.0))
    models[SOFA2].append(m)
    scene.model_buffers(SOFA2)

    # TABLE2:
    scene.load_model(TABLE2, "table2")
    m = IDENTITY
    m = translate(m, vec3(4600.0, -890.0, 5200.0))
    m = rotate(m, radians(180.0), Y)
    m = scale(m, vec3(50.0, 50.0, 50.0))
    models[TABLE2].append(m)
    scene.model_buffers(TABLE2)

    # TABLE3:
    scene.load_model(TABLE3, "table3")
    m = IDENTITY
    m = translate(m, vec3(4600.0, -890.0, 5900.0))
    m = scale(m, vec3(15.0, 15.0, 15.0))
    models[TABLE3].append(m)
    scene.model_buffers(TABLE3)

    # TABLE4:
    scene.load_model(TABLE4, "table4")
    m = IDENTITY
    m = translate(m, vec3(4600.0, -890.0, 6400.0))
    m = scale(m, vec3(300.0, 300.0, 300.0))
    models[TABLE4].append(m)
    scene.model_buffers(TABLE4)

    # CABINET1:
    scene.load_model(CABINET1, "cabinet1")
    m = IDENTITY
    m = translate(m, vec3(4200.0, 200.0, 7550.0))
    m = rotate(m, radians(90.0), X)
    m = scale(m, vec3(100.0, 100.0, 115.0))
    models[CABINET1].append(m)
    scene.model_buffers(CABINET1)

    # CASHIER6:
    cubes[CASHIER6] = cubesphere(200.0, 1, True)
    m = IDENTITY
    m = translate(m, vec3(3200.0, -750.0, 7070.0))
    m = rotate(m, radians(270.0), Y)
    m = scale(m, vec3(1.0, 1.2, 4.0))
    models[CASHIER6].append(m)
    scene.cube_buffers(CASHIER6)

    # SCREEN:
    m = IDENTITY
    m = translate(m, vec3(3250.0, -520.0, 7070.0))
    m = rotate(m, radians(90.0), Y)
    m = scale(m, vec3(0.1, 1.6, 2.8))
    models[SCREEN].append(m)
    m = translate(m, vec3(0.0, -35.0, 0.0))
    m = scale(m, vec3(2.0, 0.6, 0.2))
    models[SCREEN].append(m)
    scene.cube_buffers(SCREEN)

    # COUCH2:
    scene.load_model(COUCH2, "couch2")
    m = IDENTITY
    m = translate(m, vec3(2800.0, -800.0, 1200.0))
    m = rotate(m, radians(-90.0), X)
    m = rotate(m, radians(-90.0), Z)
    m = scale(m, vec3(150.0, 150.0, 150.0))
    models[COUCH2].append(m)
    m = IDENTITY
    m = translate(m, vec3(2800.0, -800.0, 2500.0))
    m = rotate(m, radians(-90.0), X)
    m = rotate(m, radians(-90.0), Z)
    m = scale(m, vec3(150.0, 150.0, 150.0))
    models[COUCH2].append(m)
    scene.model_buffers(COUCH2)

    # SOFA:
    scene.load_model(SOFA, "sofa")
    m = IDENTITY
    m = translate(m, vec3(3650.0, -900.0, 1600.0))
    m = rotate(m, radians(-90.0), X)
    m = rotate(m, radians(-90.0), Z)
    m = scale(m, vec3(250.0, 250.0, 250.0))
    models[SOFA].append(m)
    m = IDENTITY
    m = translate(m, vec3(3650.0, -900.0, 2500.0))
    m = rotate(m, radians(-90.0), X)
    m = rotate(m, radians(-90.0), Z)
    m = scale(m, vec3(250.0, 250.0, 250.0))
    models[SOFA].append(m)
    scene.model_buffers(SOFA)

    # TABLE5:
    scene.load_model(TABLE5, "table5")
    m = IDENTITY
    m = translate(m, vec3(2800.0, -900.0, 6100.0))
    m = rotate(m, radians(-90.0), X)
    m = rotate(m, radians(-90.0), Z)
    m = scale(m, vec3(1000.0, 1000.0, 1000.0))
    models[TABLE5].append(m)
    m = IDENTITY
    m = translate(m, vec3(2800.0, -900.0, 5400.0))
    m = rotate(m, radians(-90.0), X)
    m = rotate(m, radians(-90.0), Z)
    m = scale(m, vec3(1000.0, 1000.0, 1000.0))
    models[TABLE5].append(m)
    scene.model_buffers(TABLE5)

    # SHOP_BLOOR
    m = IDENTITY
    m = translate(m, vec3(2500.0, -280.0, 1600.0))
    m = rotate(m, radians(90.0), Y)
    m = scale(m, vec3(25.0, 9.8, 0.05))
    models[SHOP_BLOOR].append(m)
    m = IDENTITY
    m = translate(m, vec3(2500.0, 50.0, 4100.0))
    m = rotate(m, radians(90.0), Y)
    m = scale(m, vec3(18.1, 4.3, 0.05))
    models[SHOP_BLOOR].append(m)
    m = IDENTITY
    m = translate(m, vec3(2500.0, -280.0, 6600.0))
    m = rotate(m, radians(90.0), Y)
    m = scale(m, vec3(25.0, 9.8, 0.05))
    models[SHOP_BLOOR].append(m)

    scene.cube_buffers(SHOP_BLOOR)
    # -----------------------------------------------------------------------------------------
    # First FLOOR:::::::::::::::::::::::::::::::::::::::
    m = IDENTITY
    m = translate(m, vec3(3800.0, -300.0 + 1300.0, 4100.0))  # oldZ = -2850 , I added 13150
    m = rotate(m, radians(180.0), Y)
    m = scale(m, vec3(4.5, 2.1, 13.7))
    models[FURN_STORE].append(m)
    cubes[FURN_STORE] = cubes[FURN_STORE].reversed()
    scene.cube_buffers(FURN_STORE)

    # FURN_GROUND
    m = IDENTITY
    m = translate(m, vec3(3800.0, -900.0 + 1300.0, 4100.0))  # oldZ = -2850 , I added 13150
    m = rotate(m, radians(180.0), Y)
    m = scale(m, vec3(4.5, 0.005, 13.7))
    models[FURN_GROUND].append(m)
    cubes[FURN_GROUND] = cubes[FURN_GROUND].reversed()
    scene.cube_buffers(FURN_GROUND)

    # CIRCLE_LIGHT6:
    m = IDENTITY
    m = translate(m, vec3(3800.0, 230.0 + 1300.0, 1700.0))
    m = scale(m, vec3(3.0, 3.0, 3.0))
    models[CIRCLE_LIGHT6].append(m)
    for _ in range(0, 3):
        m = translate(m, vec3(0.0, 0.0, 500.0))
        models[CIRCLE_LIGHT6].append(m)
    scene.cylinder_buffers(CIRCLE_LIGHT6)

    # BED:
    m = IDENTITY
    m = translate(m, vec3(4600.0, -900.0 + 1300.0, 700.0))
    m = rotate(m, radians(-90.0), X)
    m = scale(m, vec3(500.0, 500.0, 500.0))
    models[BED].append(m)
    scene.model_buffers(BED)

    # SOFA1:
    m = IDENTITY
    m = translate(m, vec3(4600.0, -750.0 + 1300.0, 1700.0))
    m = rotate(m, radians(-90.0), X)
    m = scale(m, vec3(300.0, 300.0, 300.0))
    models[SOFA1].append(m)
    m = IDENTITY
    m = translate(m, vec3(4600.0, -750.0 + 1300.0, 2300.0))
    m = rotate(m, radians(-90.0), X)
    m = scale(m, vec3(300.0, 300.0, 300.0))
    models[SOFA1].append(m)
    scene.model_buffers(SOFA1)

    # SOFA2:
    m = IDENTITY
    m = translate(m, vec3(4600.0, -590.0 + 1300.0, 3100.0))
    m = rotate(m, radians(-90.0), Y)
    m = scale(m, vec3(500.0, 500.0, 500.0))
    models[SOFA2].append(m)
    m = IDENTITY
    m = translate(m, vec3(4600.0, -590.0 + 1300.0, 4100.0))
    m = rotate(m, radians(-90.0), Y)
    m = scale(m, vec3(500.0, 500.0, 500.0))
    models[SOFA2].append(m)
    scene.model_buffers(SOFA2)

    # TABLE2:
    m = IDENTITY
    m = translate(m, vec3(4600.0, -890.0 + 1300.0, 5200.0))
    m = rotate(m, radians(180.0), Y)
    m = scale(m, vec3(50.0, 50.0, 50.0))
    models[TABLE2].append(m)
    scene.model_buffers(TABLE2)

    # TABLE3:
    m = IDENTITY
    m = translate(m, vec3(4600.0, -890.0 + 1300.0, 5900.0))
    m = scale(m, vec3(15.0, 15.0, 15.0))
    models[TABLE3].append(m)
    scene.model_buffers(TABLE3)

    # TABLE4:
    m = IDENTITY
    m = translate(m, vec3(4600.0, -890.0 + 1300.0, 6400.0))
    m = scale(m, vec3(300.0, 300.0, 300.0))
    models[TABLE4].append(m)
    scene.model_buffers(TABLE4)

    # CABINET1:
    m = IDENTITY
    m = translate(m, vec3(4200.0, 200.0 + 1300.0, 7550.0))
    m = rotate(m, radians(90.0), X)
    m = scale(m, vec3(100.0, 100.0, 115.0))
    models[CABINET1].append(m)
    scene.model_buffers(CABINET1)

    # CASHIER6:
    m = IDENTITY
    m = translate(m, vec3(3200.0, -750.0 + 1300.0, 7070.0))
    m = rotate(m, radians(270.0), Y)
    m = scale(m, vec3(1.0, 1.2, 4.0))
    models[CASHIER6].append(m)
    scene.cube_buffers(CASHIER6)

    # SCREEN:
    m = IDENTITY
    m = translate(m, vec3(3250.0, -520.0 + 1300.0, 7070.0))
    m = rotate(m, radians(90.0), Y)
    m = scale(m, vec3(0.1, 1.6, 2.8))
    models[SCREEN].append(m)
    m = translate(m, vec3(0.0, -35.0, 0.0))
    m = scale(m, vec3(2.0, 0.6, 0.2))
    models[SCREEN].append(m)
    scene.cube_buffers(SCREEN)

    # COUCH2:
    m = IDENTITY
    m = translate(m, vec3(2800.0, -800.0 + 1300.0, 1200.0))
    m = rotate(m, radians(-90.0), X)
    m = rotate(m, radians(-90.0), Z)
    m = scale(m, vec3(150.0, 150.0, 150.0))
    models[COUCH2].append(m)
    m = IDENTITY
    m = translate(m, vec3(2800.0, -800.0 + 1300.0, 2500.0))
    m = rotate(m, radians(-90.0), X)
    m = rotate(m, radians(-90.0), Z)
    m = scale(m, vec3(150.0, 150.0, 150.0))
    models[COUCH2].append(m)
    scene.model_buffers(COUCH2)

    # SOFA:
    m = IDENTITY
    m = translate(m, vec3(3650.0, -900.0 + 1300.0, 1600.0))
    m = rotate(m, radians(-90.0), X)
    m = rotate(m, radians(-90.0), Z)
    m = scale(m, vec3(250.0, 250.0, 250.0))
    models[SOFA].append(m)
    m = IDENTITY
    m = translate(m, vec3(3650.0, -900.0 + 1300.0, 2500.0))
    m = rotate(m, radians(-90.0), X)
    m = rotate(m, radians(-90.0), Z)
    m = scale(m, vec3(250.0, 250.0, 250.0))
    models[SOFA].append(m)
    scene.model_buffers(SOFA)

    # TABLE5:
    m = IDENTITY
    m = translate(m, vec3(2800.0, -900.0 + 1300.0, 6100.0))
    m = rotate(m, radians(-90.0), X)
    m = rotate(m, radians(-90.0), Z)
    m = scale(m, vec3(1000.0, 1000.0, 1000.0))
    models[TABLE5].append(m)
    m = IDENTITY
    m = translate(m, vec3(2800.0, -900.0 + 1300.0, 5400.0))
    m = rotate(m, radians(-90.0), X)
    m = rotate(m, radians(-90.0), Z)
    m = scale(m, vec3(1000.0, 1000.0, 1000.0))
    models[TABLE5].append(m)
    scene.model_buffers(TABLE5)

    # SHOP_BLOOR
    m = IDENTITY
    m = translate(m, vec3(2500.0, -280.0 + 1300.0, 1600.0))
    m = rotate(m, radians(90.0), Y)
    m = scale(m, vec3(25.0, 9.8, 0.05))
    models[SHOP_BLOOR].append(m)
    m = IDENTITY
    m = translate(m, vec3(2500.0, 50.0 + 1300.0, 4100.0))
    m = rotate(m, radians(90.0), Y)
    m = scale(m, vec3(18.1, 4.3, 0.05))
    models[SHOP_BLOOR].append(m)
    m = IDENTITY
    m = translate(m, vec3(2500.0, -280.0 + 1300.0, 6600.0))
    m = rotate(m, radians(90.0), Y)
    m = scale(m, vec3(25.0, 9.8, 0.05))
    models[SHOP_BLOOR].append(m)

    scene.cube_buffers(SHOP_BLOOR)

    # -----------------------------------------------------------------------------------------
    # First FLOOR:::::::::::::::::::::::::::::::::::::::
    m = IDENTITY
    m = translate(m, vec3(3800.0, -300.0 + 2600.0, 4100.0))  # oldZ = -2850 , I added 13150
    m = rotate(m, radians(180.0), Y)
    m = scale(m, vec3(4.5, 2.1, 13.7))
    models[FURN_STORE].append(m)
    cubes[FURN_STORE] = cubes[FURN_STORE].reversed()
    scene.cube_buffers(FURN_STORE)

    # FURN_GROUND
    m = IDENTITY
    m = translate(m, vec3(3800.0, -900.0 + 2600.0, 4100.0))  # oldZ = -2850 , I added 13150
    m = rotate(m, radians(180.0), Y)
    m = scale(m, vec3(4.5, 0.005, 13.7))
    models[FURN_GROUND].append(m)
    # cubes[FURN_GROUND].reverseNormals();
    scene.cube_buffers(FURN_GROUND)

    # CIRCLE_LIGHT6:
    m = IDENTITY
    m = translate(m, vec3(3800.0, 230.0 + 2600.0, 1700.0))
    m = scale(m, vec3(3.0, 3.0, 3.0))
    models[CIRCLE_LIGHT6].append(m)
    for _ in range(0, 3):
        m = translate(m, vec3(0.0, 0.0, 500.0))
        models[CIRCLE_LIGHT6].append(m)
    scene.cylinder_buffers(CIRCLE_LIGHT6)

    # BED:
    m = IDENTITY
    m = translate(m, vec3(4600.0, -900.0 + 2600.0, 700.0))
    m = rotate(m, radians(-90.0), X)
    m = scale(m, vec3(500.0, 500.0, 500.0))
    models[BED].append(m)
    scene.model_buffers(BED)

    # SOFA1:
    m = IDENTITY
    m = translate(m, vec3(4600.0, -750.0 + 2600.0, 1700.0))
    m = rotate(m, radians(-90.0), X)
    m = scale(m, vec3(300.0, 300.0, 300.0))
    models[SOFA1].append(m)
    m = IDENTITY
    m = translate(m, vec3(4600.0, -750.0 + 2600.0, 2300.0))
    m = rotate(m, radians(-90.0), X)
    m = scale(m, vec3(300.0, 300.0, 300.0))
    models[SOFA1].append(m)
    scene.model_buffers(SOFA1)

    # SOFA2:
    m = IDENTITY
    m = translate(m, vec3(4600.0, -590.0 + 2600.0, 3100.0))
    m = rotate(m, radians(-90.0), Y)
    m = scale(m, vec3(500.0, 500.0, 500.0))
    models[SOFA2].append(m)
    m = IDENTITY
    m = translate(m, vec3(4600.0, -590.0 + 2600.0, 4100.0))
    m = rotate(m, radians(-90.0), Y)
    m = scale(m, vec3(500.0, 500.0, 500.0))
    models[SOFA2].append(m)
    scene.model_buffers(SOFA2)

    # TABLE2:
    m = IDENTITY
    m = translate(m, vec3(4600.0, -890.0 + 2600.0, 5200.0))
    m = rotate(m, radians(180.0), Y)
    m = scale(m, vec3(50.0, 50.0, 50.0))
    models[TABLE2].append(m)
    scene.model_buffers(TABLE2)

    # TABLE3:
    m = IDENTITY
    m = translate(m, vec3(4600.0, -890.0 + 2600.0, 5900.0))
    m = scale(m, vec3(15.0, 15.0, 15.0))
    models[TABLE3].append(m)
    scene.model_buffers(TABLE3)

    # TABLE4:
    m = IDENTITY
    m = translate(m, vec3(4600.0, -890.0 + 2600.0, 6400.0))
    m = scale(m, vec3(300.0, 300.0, 300.0))
    models[TABLE4].append(m)
    scene.model_buffers(TABLE4)

    # CABINET1:
    m = IDENTITY
    m = translate(m, vec3(4200.0, 200.0 + 2600.0, 7550.0))
    m = rotate(m, radians(90.0), X)
    m = scale(m, vec3(100.0, 100.0, 115.0))
    models[CABINET1].append(m)
    scene.model_buffers(CABINET1)

    # CASHIER6:
    m = IDENTITY
    m = translate(m, vec3(3200.0, -750.0 + 2600.0, 7070.0))
    m = rotate(m, radians(270.0), Y)
    m = scale(m, vec3(1.0, 1.2, 4.0))
    models[CASHIER6].append(m)
    scene.cube_buffers(CASHIER6)

    # SCREEN:
    m = IDENTITY
    m = translate(m, vec3(3250.0, -520.0 + 2600.0, 7070.0))
    m = rotate(m, radians(90.0), Y)
    m = scale(m, vec3(0.1, 1.6, 2.8))
    models[SCREEN].append(m)
    m = translate(m, vec3(0.0, -35.0, 0.0))
    m = scale(m, vec3(2.0, 0.6, 0.2))
    models[SCREEN].append(m)
    scene.cube_buffers(SCREEN)

    # COUCH2:
    m = IDENTITY
    m = translate(m, vec3(2800.0, -800.0 + 2600.0, 1200.0))
    m = rotate(m, radians(-90.0), X)
    m = rotate(m, radians(-90.0), Z)
    m = scale(m, vec3(150.0, 150.0, 150.0))
    models[COUCH2].append(m)
    m = IDENTITY
    m = translate(m, vec3(2800.0, -800.0 + 2600.0, 2500.0))
    m = rotate(m, radians(-90.0), X)
    m = rotate(m, radians(-90.0), Z)
    m = scale(m, vec3(150.0, 150.0, 150.0))
    models[COUCH2].append(m)
    scene.model_buffers(COUCH2)

    # SOFA:
    m = IDENTITY
    m = translate(m, vec3(3650.0, -900.0 + 2600.0, 1600.0))
    m = rotate(m, radians(-90.0), X)
    m = rotate(m, radians(-90.0), Z)
    m = scale(m, vec3(250.0, 250.0, 250.0))
    models[SOFA].append(m)
    m = IDENTITY
    m = translate(m, vec3(3650.0, -900.0 + 2600.0, 2500.0))
    m = rotate(m, radians(-90.0), X)
    m = rotate(m, radians(-90.0), Z)
    m = scale(m, vec3(250.0, 250.0, 250.0))
    models[SOFA].append(m)
    scene.model_buffers(SOFA)

    # TABLE5:
    m = IDENTITY
    m = translate(m, vec3(2800.0, -900.0 + 2600.0, 6100.0))
    m = rotate(m, radians(-90.0), X)
    m = rotate(m, radians(-90.0), Z)
    m = scale(m, vec3(1000.0, 1000.0, 1000.0))
    models[TABLE5].append(m)
    m = IDENTITY
    m = translate(m, vec3(2800.0, -900.0 + 2600.0, 5400.0))
    m = rotate(m, radians(-90.0), X)
    m = rotate(m, radians(-90.0), Z)
    m = scale(m, vec3(1000.0, 1000.0, 1000.0))
    models[TABLE5].append(m)
    scene.model_buffers(TABLE5)

    # SHOP_BLOOR
    m = IDENTITY
    m = translate(m, vec3(2500.0, -280.0 + 2600.0, 1600.0))
    m = rotate(m, radians(90.0), Y)
    m = scale(m, vec3(25.0, 9.8, 0.05))
    models[SHOP_BLOOR].append(m)
    m = IDENTITY
    m = translate(m, vec3(2500.0, 50.0 + 2600.0, 4100.0))
    m = rotate(m, radians(90.0), Y)
    m = scale(m, vec3(18.1, 4.3, 0.05))
    models[SHOP_BLOOR].append(m)
    m = IDENTITY
    m = translate(m, vec3(2500.0, -280.0 + 2600.0, 6600.0))
    m = rotate(m, radians(90.0), Y)
    m = scale(m, vec3(25.0, 9.8, 0.05))
    models[SHOP_BLOOR].append(m)

    scene.cube_buffers(SHOP_BLOOR)
