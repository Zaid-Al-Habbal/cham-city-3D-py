"""Scene area: elevator (converted from Scene.cpp by tools/port_scene.py)."""

from __future__ import annotations

from pyglm.glm import radians, rotate, scale, translate, vec3

from ..geometry import cubesphere, cylinder
from .builder import SceneBuilder
from .common import IDENTITY, Y
from .names import (
    BUTTOMS,
    ELEVATOR_BAR,
    ELEVATOR_BLOOR,
    ELEVATOR_BODY,
    ELEVATOR_DOOR,
    ELEVATOR_ENTRY,
    ELEVATOR_INSIDE,
)


def build(scene: SceneBuilder) -> None:
    cubes, cylinders, models = scene.cubes, scene.cylinders, scene.models
    # ELEVATOR START HERE:

    # ..ELEVATOR_BAR:
    cylinders[ELEVATOR_BAR] = cylinder(70.0 * 1.0, 70.0 * 1.0, 4100.0 * 1.0, 36, 1, True, 2)
    m = IDENTITY
    m = translate(m, vec3(-9000.0, 1100.0, 4000.0))
    models[ELEVATOR_BAR].append(m)
    m = translate(m, vec3(0.0, 0.0, -1000.0))
    models[ELEVATOR_BAR].append(m)
    scene.cylinder_buffers(ELEVATOR_BAR)

    # ..ELEVATOR_BLOOR:
    cubes[ELEVATOR_BLOOR] = cubesphere(100.0 * 1.0, 1, True)
    m = IDENTITY
    m = translate(m, vec3(-9500.0, 500.0, 3500.0))
    m = rotate(m, radians(180.0), Y)
    m = scale(m, vec3(7.0, 47.0, 10.0))
    models[ELEVATOR_BLOOR].append(m)
    scene.cube_buffers(ELEVATOR_BLOOR)

    # ELEVATOR_BODY:
    cubes[ELEVATOR_BODY] = cubesphere(98.0 * 1.0, 1, True)
    m = IDENTITY
    m = translate(m, vec3(-9530.0, -900.0, 3500.0))
    m = scale(m, vec3(7.0, 0.2, 10.0))
    models[ELEVATOR_BODY].append(m)
    m = IDENTITY
    m = translate(m, vec3(-9530.0, 200.0, 3500.0))
    m = scale(m, vec3(7.0, 3.0, 10.0))
    models[ELEVATOR_BODY].append(m)
    scene.resize_instances(ELEVATOR_BODY, 2)
    scene.cube_buffers(ELEVATOR_BODY)

    # ELEVATOR_INSIDE:
    cubes[ELEVATOR_INSIDE] = cubesphere(98.0 * 1.0, 1, False)
    m = IDENTITY
    m = translate(m, vec3(-9780.0, -430.0, 2950.0))
    m = scale(m, vec3(2.0, 8.1, 0.1))
    models[ELEVATOR_INSIDE].append(m)
    scene.resize_instances(ELEVATOR_INSIDE, 1)
    scene.cube_buffers(ELEVATOR_INSIDE)

    # BUTTOMS:
    cubes[BUTTOMS] = cubesphere(98.0 * 1.0, 1, False)
    m = IDENTITY
    m = translate(m, vec3(-9780.0, -430.0, 2960.0))
    m = scale(m, vec3(1.0, 1.0, 0.05))
    models[BUTTOMS].append(m)
    scene.resize_instances(BUTTOMS, 1)
    scene.cube_buffers(BUTTOMS)

    # ELEVATOR_ENTRY: the Diffence between left and right is 1455.0f
    # GROUND FLOOR::::::::::::::::
    # LEFT:
    cubes[ELEVATOR_ENTRY] = cubesphere(100.0 * 1.0, 1, False)
    m = IDENTITY
    m = translate(m, vec3(-9940.0, -300.0, 2850.0))
    m = rotate(m, radians(-90.0), Y)
    m = scale(m, vec3(5.2, 11.0, 0.1))
    models[ELEVATOR_ENTRY].append(m)
    # RIGHT:
    m = IDENTITY
    m = translate(m, vec3(-9940.0, -300.0, 4195.0))
    m = rotate(m, radians(90.0), Y)
    m = scale(m, vec3(5.2, 11.0, 0.1))
    models[ELEVATOR_ENTRY].append(m)
    scene.cube_buffers(ELEVATOR_ENTRY)

    # ELEVATOR_DOOR: the Diffence between left and right is 1455.0f
    # LEFT:
    cubes[ELEVATOR_DOOR] = cubesphere(95.0 * 1.0, 1, False)
    m = IDENTITY
    m = translate(m, vec3(-9940.0, -300.0, 2850.0))
    m = scale(m, vec3(0.03, 10.0, 4.5))
    models[ELEVATOR_DOOR].append(m)
    # RIGHT:
    m = IDENTITY
    m = translate(m, vec3(-9940.0, -300.0, 4195.0))
    m = scale(m, vec3(0.03, 10.0, 4.5))
    models[ELEVATOR_DOOR].append(m)
    scene.cube_buffers(ELEVATOR_DOOR)

    # FIRST FLOOR::::::::::::::::
    # LEFT:
    cubes[ELEVATOR_ENTRY] = cubesphere(100.0 * 1.0, 1, False)
    m = IDENTITY
    m = translate(m, vec3(-9940.0, -300.0 + 1300.0, 2850.0))
    m = rotate(m, radians(-90.0), Y)
    m = scale(m, vec3(5.2, 11.0, 0.1))
    models[ELEVATOR_ENTRY].append(m)
    # RIGHT:
    m = IDENTITY
    m = translate(m, vec3(-9940.0, -300.0 + 1300.0, 4195.0))
    m = rotate(m, radians(90.0), Y)
    m = scale(m, vec3(5.2, 11.0, 0.1))
    models[ELEVATOR_ENTRY].append(m)
    scene.cube_buffers(ELEVATOR_ENTRY)

    # ELEVATOR_DOOR: the Diffence between left and right is 1455.0f
    # LEFT:
    cubes[ELEVATOR_DOOR] = cubesphere(95.0 * 1.0, 1, False)
    m = IDENTITY
    m = translate(m, vec3(-9940.0, -300.0 + 1300.0, 2850.0))
    m = scale(m, vec3(0.03, 10.0, 4.5))
    models[ELEVATOR_DOOR].append(m)
    # RIGHT:
    m = IDENTITY
    m = translate(m, vec3(-9940.0, -300.0 + 1300.0, 4195.0))
    m = scale(m, vec3(0.03, 10.0, 4.5))
    models[ELEVATOR_DOOR].append(m)
    scene.cube_buffers(ELEVATOR_DOOR)

    # SECOND FLOOR::::::::::::::::
    # LEFT:
    cubes[ELEVATOR_ENTRY] = cubesphere(100.0 * 1.0, 1, False)
    m = IDENTITY
    m = translate(m, vec3(-9940.0, -300.0 + 2600.0, 2850.0))
    m = rotate(m, radians(-90.0), Y)
    m = scale(m, vec3(5.2, 11.0, 0.1))
    models[ELEVATOR_ENTRY].append(m)
    # RIGHT:
    m = IDENTITY
    m = translate(m, vec3(-9940.0, -300.0 + 2600.0, 4195.0))
    m = rotate(m, radians(90.0), Y)
    m = scale(m, vec3(5.2, 11.0, 0.1))
    models[ELEVATOR_ENTRY].append(m)
    scene.cube_buffers(ELEVATOR_ENTRY)

    # ELEVATOR_DOOR: the Diffence between left and right is 1455.0f
    # LEFT:
    cubes[ELEVATOR_DOOR] = cubesphere(95.0 * 1.0, 1, False)
    m = IDENTITY
    m = translate(m, vec3(-9940.0, -300.0 + 2600.0, 2850.0))
    m = scale(m, vec3(0.03, 10.0, 4.5))
    models[ELEVATOR_DOOR].append(m)
    # RIGHT:
    m = IDENTITY
    m = translate(m, vec3(-9940.0, -300.0 + 2600.0, 4195.0))
    m = scale(m, vec3(0.03, 10.0, 4.5))
    models[ELEVATOR_DOOR].append(m)
    scene.resize_instances(ELEVATOR_DOOR, 6)
    scene.cube_buffers(ELEVATOR_DOOR)
