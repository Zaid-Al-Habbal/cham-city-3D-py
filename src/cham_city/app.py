"""Window, GL context and main loop."""

from __future__ import annotations

import time

import moderngl
import pygame
from pyglm import glm

from . import config
from .camera import Camera
from .geometry import cubesphere, cylinder, torus
from .gfx.lighting import Lighting
from .gfx.mesh import Mesh
from .gfx.shader import Shader
from .gfx.texture import solid_texture
from .input import Input


def _create_window() -> pygame.Surface:
    """Create the GL window, relaxing MSAA and then vsync if the driver lacks them."""
    last: pygame.error | None = None
    for samples, vsync in ((config.MSAA_SAMPLES, 1), (config.MSAA_SAMPLES, 0), (0, 1), (0, 0)):
        try:
            return _open(samples, vsync)
        except pygame.error as exc:
            last = exc
    raise RuntimeError(f"could not create an OpenGL 3.3 window: {last}")


def _open(samples: int, vsync: int) -> pygame.Surface:
    pygame.display.gl_set_attribute(pygame.GL_CONTEXT_MAJOR_VERSION, config.GL_VERSION[0])
    pygame.display.gl_set_attribute(pygame.GL_CONTEXT_MINOR_VERSION, config.GL_VERSION[1])
    pygame.display.gl_set_attribute(pygame.GL_CONTEXT_PROFILE_MASK, pygame.GL_CONTEXT_PROFILE_CORE)
    pygame.display.gl_set_attribute(pygame.GL_CONTEXT_FORWARD_COMPATIBLE_FLAG, 1)
    pygame.display.gl_set_attribute(pygame.GL_MULTISAMPLEBUFFERS, 1 if samples else 0)
    pygame.display.gl_set_attribute(pygame.GL_MULTISAMPLESAMPLES, samples)
    pygame.display.gl_set_attribute(pygame.GL_DEPTH_SIZE, 24)
    return pygame.display.set_mode(
        config.WINDOW_SIZE, pygame.OPENGL | pygame.DOUBLEBUF | pygame.RESIZABLE, vsync=vsync
    )


def run(max_frames: int | None = None) -> None:
    """Open the window and render the placeholder test scene until closed."""
    pygame.display.init()
    pygame.display.set_caption("Cham City 3D")
    _create_window()
    ctx = moderngl.create_context(require=330)
    ctx.enable(moderngl.DEPTH_TEST | moderngl.CULL_FACE)

    shader = Shader(ctx, "mainShader.vs", "mainShader.fs")
    lighting = Lighting()
    lighting.apply(shader)
    white = solid_texture(ctx, (200, 200, 200, 255))

    meshes = [
        (Mesh(ctx, shader.program, cubesphere(1.0, 1, False)), glm.vec3(-2.5, 0, -6)),
        (Mesh(ctx, shader.program, cylinder(0.7, 0.7, 1.5, 36, 1, True, 2)), glm.vec3(0, 0, -6)),
        (Mesh(ctx, shader.program, torus(0.8, 0.3, 36, 18, True, 2)), glm.vec3(2.5, 0, -6)),
    ]

    camera = Camera()
    camera.movement_speed = 5.0  # the test scene is tiny compared with the city
    controls = Input(camera)
    clock = pygame.time.Clock()
    frame = 0
    running = True
    start = time.perf_counter()
    while running:
        dt = clock.tick(config.TARGET_FPS) / 1000.0
        for event in pygame.event.get():
            running = controls.handle_event(event) and running
        controls.update(dt)

        width, height = pygame.display.get_window_size()
        ctx.viewport = (0, 0, width, height)
        ctx.clear(0.53, 0.7, 0.9)
        projection = glm.perspective(
            glm.radians(camera.zoom), width / max(height, 1), config.NEAR_PLANE, config.FAR_PLANE
        )
        shader.set("view", camera.view_matrix())
        shader.set("projection", projection)
        shader.set("viewPos", camera.position)
        shader.set("textureCnt", 1.0)
        shader.set("alpha", 1.0)
        shader.set("shininess", 32.0)
        shader.set("texture_diffuse1", 0)
        shader.set("texture_specular1", 1)
        white.use(0)
        white.use(1)
        t = time.perf_counter() - start
        for i, (mesh, pos) in enumerate(meshes):
            mesh.set_instances([glm.rotate(glm.translate(pos), t * (0.5 + 0.3 * i), glm.vec3(0.3, 1, 0.1))])
            mesh.draw()

        pygame.display.flip()
        frame += 1
        if max_frames is not None and frame >= max_frames:
            break
    pygame.quit()
