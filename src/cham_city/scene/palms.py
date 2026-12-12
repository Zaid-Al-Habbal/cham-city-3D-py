"""Scene area: palms (converted from Scene.cpp by tools/port_scene.py)."""

from __future__ import annotations

from pyglm.glm import scale, translate, vec3

from .builder import SceneBuilder
from .common import IDENTITY
from .names import (
    PALM,
    PALM_LEAVES,
)


def build(scene: SceneBuilder) -> None:
    models = scene.models
    # PALM:
    # LEFT SIDE:

    scene.load_model(PALM, "palm")
    m = IDENTITY
    m = translate(m, vec3(-3200.0, -1200.0, 3500.0 - 300.0))
    m = scale(m, vec3(5.0, 4.0, 5.0))
    models[PALM].append(m)

    m = IDENTITY
    m = translate(m, vec3(-3000.0, -1200.0, 4000.0 - 300.0))
    m = scale(m, vec3(5.0, 5.0, 5.0))
    models[PALM].append(m)
    m = IDENTITY
    m = translate(m, vec3(-3400.0, -1200.0, 4450.0 - 300.0))
    m = scale(m, vec3(5.0, 5.0, 5.0))
    models[PALM].append(m)

    m = IDENTITY
    m = translate(m, vec3(-3200.0, -1200.0, 5000.0 - 300.0))
    m = scale(m, vec3(5.0, 6.0, 5.0))
    models[PALM].append(m)

    # RIGHT SIDE:
    m = IDENTITY
    m = translate(m, vec3(-6200.0, -1200.0, 3500.0 - 300.0))
    m = scale(m, vec3(5.0, 4.0, 5.0))
    models[PALM].append(m)

    m = IDENTITY
    m = translate(m, vec3(-6000.0, -1200.0, 4000.0 - 300.0))
    m = scale(m, vec3(5.0, 5.0, 5.0))
    models[PALM].append(m)
    m = IDENTITY
    m = translate(m, vec3(-6400.0, -1200.0, 4450.0 - 300.0))
    m = scale(m, vec3(5.0, 5.0, 5.0))
    models[PALM].append(m)

    m = IDENTITY
    m = translate(m, vec3(-6200.0, -1200.0, 5000.0 - 300.0))
    m = scale(m, vec3(5.0, 6.0, 5.0))
    models[PALM].append(m)

    scene.model_buffers(PALM)

    # PALM_LEAVES:
    # LEFT SIDE:

    scene.load_model(PALM_LEAVES, "palm")
    m = IDENTITY
    m = translate(m, vec3(-3200.0, -100.0, 3500.0 - 300.0))
    m = scale(m, vec3(2.0, 2.0, 2.0))
    models[PALM_LEAVES].append(m)

    m = IDENTITY
    m = translate(m, vec3(-3000.0, 450.0, 4000.0 - 300.0))
    m = scale(m, vec3(2.0, 2.0, 2.0))
    models[PALM_LEAVES].append(m)
    m = IDENTITY
    m = translate(m, vec3(-3400.0, 450.0, 4450.0 - 300.0))
    m = scale(m, vec3(2.0, 2.0, 2.0))
    models[PALM_LEAVES].append(m)

    m = IDENTITY
    m = translate(m, vec3(-3200.0, 500.0, 5000.0 - 300.0))
    m = scale(m, vec3(3.0, 3.0, 3.0))
    models[PALM_LEAVES].append(m)

    # RIGHT SIDE:
    m = IDENTITY
    m = translate(m, vec3(-6200.0, -100.0, 3500.0 - 300.0))
    m = scale(m, vec3(2.0, 2.0, 2.0))
    models[PALM_LEAVES].append(m)

    m = IDENTITY
    m = translate(m, vec3(-6000.0, 450.0, 4000.0 - 300.0))
    m = scale(m, vec3(2.0, 2.0, 2.0))
    models[PALM_LEAVES].append(m)
    m = IDENTITY
    m = translate(m, vec3(-6400.0, 450.0, 4450.0 - 300.0))
    m = scale(m, vec3(2.0, 2.0, 2.0))
    models[PALM_LEAVES].append(m)

    m = IDENTITY
    m = translate(m, vec3(-6200.0, 500.0, 5000.0 - 300.0))
    m = scale(m, vec3(3.0, 3.0, 3.0))
    models[PALM_LEAVES].append(m)

    scene.model_buffers(PALM_LEAVES)
    # --------------------------------------------------------------------------------
