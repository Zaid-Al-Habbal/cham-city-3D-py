"""Window, GL context and main loop (port of ``main.cpp`` and the window part of ``Controller``)."""

from __future__ import annotations

import time
from dataclasses import dataclass
from pathlib import Path

import moderngl
import pygame
from PIL import Image

from . import config
from .audio.engine import AudioEngine
from .controller import Controller
from .render.renderer import Renderer
from .scene import build_scene


@dataclass
class Options:
    max_frames: int | None = None
    screenshot: Path | None = None
    night: bool = False
    drive: bool = False
    audio: bool = True
    camera: tuple[float, ...] | None = None  # x, y, z[, yaw, pitch]
    correct_specular: bool = False
    capture_mouse: bool = True


def _open(samples: int, vsync: int) -> pygame.Surface:
    gl = pygame.display.gl_set_attribute
    gl(pygame.GL_CONTEXT_MAJOR_VERSION, config.GL_VERSION[0])
    gl(pygame.GL_CONTEXT_MINOR_VERSION, config.GL_VERSION[1])
    gl(pygame.GL_CONTEXT_PROFILE_MASK, pygame.GL_CONTEXT_PROFILE_CORE)
    gl(pygame.GL_CONTEXT_FORWARD_COMPATIBLE_FLAG, 1)
    gl(pygame.GL_MULTISAMPLEBUFFERS, 1 if samples else 0)
    gl(pygame.GL_MULTISAMPLESAMPLES, samples)
    gl(pygame.GL_DEPTH_SIZE, 24)
    return pygame.display.set_mode(
        config.WINDOW_SIZE, pygame.OPENGL | pygame.DOUBLEBUF | pygame.RESIZABLE, vsync=vsync
    )


def _create_window() -> pygame.Surface:
    """Create the GL window, relaxing MSAA and then vsync if the driver lacks them."""
    last: pygame.error | None = None
    for samples, vsync in ((config.MSAA_SAMPLES, 1), (config.MSAA_SAMPLES, 0), (0, 1), (0, 0)):
        try:
            return _open(samples, vsync)
        except pygame.error as exc:
            last = exc
    raise RuntimeError(f"could not create an OpenGL 3.3 window: {last}")


def _save_screenshot(ctx: moderngl.Context, path: Path) -> None:
    width, height = pygame.display.get_window_size()
    data = ctx.screen.read(viewport=(0, 0, width, height), components=3)
    Image.frombytes("RGB", (width, height), data).transpose(Image.Transpose.FLIP_TOP_BOTTOM).save(path)


def run(options: Options | None = None) -> None:
    options = options or Options()
    if not (config.ASSET_DIR / "textures").is_dir():
        raise SystemExit(
            f"assets not found in {config.ASSET_DIR}. Run from a clone of the repository, "
            "or set CHAM_CITY_ASSETS to the assets folder (see README.md)."
        )
    pygame.display.init()
    pygame.display.set_caption("Cham City 3D")
    _create_window()
    ctx = moderngl.create_context(require=330)
    # Controller::initializeOpenGLSettings: depth test and alpha blending, no face culling.
    ctx.enable(moderngl.DEPTH_TEST | moderngl.BLEND)
    ctx.blend_func = moderngl.SRC_ALPHA, moderngl.ONE_MINUS_SRC_ALPHA

    audio = AudioEngine() if options.audio else None  # starts decoding sounds in the background
    started = time.perf_counter()
    scene = build_scene()
    renderer = Renderer(ctx, scene, correct_specular=options.correct_specular)
    print(f"loaded in {time.perf_counter() - started:.1f} s")

    controller = Controller()
    if options.camera:
        cam = controller.camera
        cam.position.x, cam.position.y, cam.position.z = options.camera[:3]
        if len(options.camera) >= 5:
            cam.yaw, cam.pitch = options.camera[3:5]
            cam._update_vectors()
    controller.is_night = options.night
    controller.camera.in_driving_mode = options.drive
    if options.capture_mouse:
        pygame.event.set_grab(True)
        pygame.mouse.set_visible(False)
        pygame.mouse.get_rel()

    clock = pygame.time.Clock()
    frame = 0
    while not controller.should_close:
        dt = clock.tick(config.TARGET_FPS) / 1000.0
        for event in pygame.event.get():
            controller.handle_event(event)
        if options.capture_mouse:
            controller.mouse_look(*pygame.mouse.get_rel())
        controller.process_input(dt)

        width, height = pygame.display.get_window_size()
        ctx.viewport = (0, 0, width, height)
        renderer.aspect = width / max(height, 1)
        renderer.render(controller, dt)
        if audio is not None:
            cam = controller.camera
            audio.update(
                tuple(cam.position),
                tuple(cam.front),
                tuple(cam.world_up),
                footstep=controller.footstep and not cam.fly and not cam.in_driving_mode,
                driving=cam.in_driving_mode,
                cues=renderer.moving.events,
            )

        frame += 1
        if options.screenshot and options.max_frames is not None and frame == options.max_frames:
            _save_screenshot(ctx, options.screenshot)
        pygame.display.flip()
        if options.max_frames is not None and frame >= options.max_frames:
            break
    if audio is not None:
        audio.shutdown()
    pygame.quit()
