"""Renderer smoke tests. They need the assets (see README), so they skip when `assets/` is missing."""

from __future__ import annotations

import re
from pathlib import Path

import numpy as np
import pytest

from cham_city import config
from cham_city.render import world
from cham_city.render.texture_table import TEXTURES
from cham_city.scene import build_scene

ASSETS_PRESENT = (config.ASSET_DIR / "textures").is_dir() and (config.ASSET_DIR / "models").is_dir()
needs_assets = pytest.mark.skipif(not ASSETS_PRESENT, reason="assets/ not present")

# The C++ indexes unordered_maps with names that were never filled in; they draw nothing.
KNOWN_UNDEFINED_TEXTURES = {"car1Tex3", "car3Spec"}


def test_texture_table_is_complete() -> None:
    assert len(TEXTURES) == 133
    assert {spec.slot for spec in TEXTURES.values()} <= {0, 1}
    assert (
        sum(not spec.flip for spec in TEXTURES.values()) == 57
    )  # everything from LOGO_TEX on is not flipped


def test_draw_script_only_uses_known_textures() -> None:
    source = Path(world.__file__).read_text()
    from cham_city.scene import names

    used = set(re.findall(r"enable\(\w+, (\w+), (\w+),", source))
    missing = {getattr(names, n) for pair in used for n in pair} - set(TEXTURES)
    assert missing == KNOWN_UNDEFINED_TEXTURES


def test_every_drawn_name_has_a_buffer_except_the_known_empty_ones() -> None:
    from cham_city.scene import names

    scene = build_scene()
    source = Path(world.__file__).read_text()
    drawn = {getattr(names, n) for n in re.findall(r"\bdraw\((\w+),", source)}
    models = {getattr(names, n) for n in re.findall(r"draw_model\((\w+)", source)}
    assert drawn - set(scene.buffers) == {names.SCREEN2}
    assert models - set(scene.model_data) == {names.CAR3}


@needs_assets
def test_texture_files_exist() -> None:
    missing = [spec.path for spec in TEXTURES.values() if not (config.ASSET_DIR / spec.path).is_file()]
    assert not missing


@needs_assets
def test_full_frame_renders(ctx) -> None:
    import moderngl
    from pyglm import glm

    from cham_city.controller import Controller
    from cham_city.render.renderer import Renderer

    ctx.enable(moderngl.DEPTH_TEST | moderngl.BLEND)
    ctx.blend_func = moderngl.SRC_ALPHA, moderngl.ONE_MINUS_SRC_ALPHA
    fbo = ctx.simple_framebuffer(config.WINDOW_SIZE)
    fbo.use()
    renderer = Renderer(ctx, build_scene())
    controller = Controller()
    controller.camera.position = glm.vec3(-4500.0, -150.0, -9000.0)
    controller.camera.yaw, controller.camera.pitch = 90.0, 5.0
    controller.camera._update_vectors()
    renderer.render(controller)
    pixels = np.frombuffer(fbo.read(components=3), dtype=np.uint8).reshape(600, 800, 3)
    assert pixels.std() > 20, "the frame should show the mall entrance, not a flat colour"
