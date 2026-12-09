"""GL smoke tests: the shader contract, instancing, `first` offsets and struct uniforms."""

from __future__ import annotations

import moderngl
import numpy as np
from pyglm import glm

from cham_city.geometry import cubesphere
from cham_city.gfx.lighting import Lighting
from cham_city.gfx.mesh import Mesh
from cham_city.gfx.shader import Shader
from cham_city.gfx.texture import solid_texture


def _setup(ctx):
    shader = Shader(ctx, "mainShader.vs", "mainShader.fs")
    fbo = ctx.simple_framebuffer((64, 64))
    fbo.use()
    return shader, fbo


def _prepare(ctx, shader):
    shader.set("view", glm.lookAt(glm.vec3(0, 0, 5), glm.vec3(0), glm.vec3(0, 1, 0)))
    shader.set("projection", glm.perspective(glm.radians(45.0), 1.0, 0.1, 100.0))
    shader.set("textureCnt", 1.0)
    shader.set("viewPos", glm.vec3(0, 0, 5))
    shader.set("alpha", 1.0)
    shader.set("shininess", 32.0)
    shader.set("texture_diffuse1", 0)
    shader.set("texture_specular1", 1)
    Lighting(num_points=2).apply(shader)


def test_shaders_compile_and_missing_uniform_is_ignored(ctx):
    for vs, fs in (("mainShader.vs", "mainShader.fs"), ("reflectionShader.vs", "reflectionShader.fs")):
        Shader(ctx, vs, fs)
    shader = Shader(ctx, "mainShader.vs", "mainShader.fs")
    assert shader.set("does_not_exist", 1.0) is False
    # The C++ typo: the shader has `texture_diffuse1`, never `texture.diffuse1`.
    assert "texture.diffuse1" not in shader
    assert "pointLights[2].position" in shader


def test_instanced_cube_draws_and_first_offset(ctx):
    shader, fbo = _setup(ctx)
    _prepare(ctx, shader)
    white = solid_texture(ctx, (255, 255, 255, 255))
    white.use(0)
    white.use(1)
    mesh = Mesh(ctx, shader.program, cubesphere(1.0, 1, False))
    mesh.set_instances([glm.mat4(1.0)])

    fbo.clear(0, 0, 0, 1)
    mesh.draw()
    full = np.frombuffer(fbo.read(components=3), dtype=np.uint8).reshape(64, 64, 3)
    assert full[32, 32].max() > 0, "cube should light up the centre pixel"

    fbo.clear(0, 0, 0, 1)
    mesh.draw(count=0)  # nothing
    assert np.frombuffer(fbo.read(components=3), dtype=np.uint8).max() == 0

    # Two instances moved apart: both must appear (per-instance matrix at locations 3-6).
    mesh.set_instances([glm.translate(glm.vec3(-1.2, 0, 0)), glm.translate(glm.vec3(1.2, 0, 0))])
    fbo.clear(0, 0, 0, 1)
    mesh.draw()
    two = np.frombuffer(fbo.read(components=3), dtype=np.uint8).reshape(64, 64, 3)
    assert two[32, 16].max() > 0 and two[32, 48].max() > 0
    assert two[32, 32].max() == 0, "gap between the two cubes stays empty"

    # `first` skips triangles: drawing only the second half leaves part of the cube out.
    mesh.set_instances([glm.mat4(1.0)])
    fbo.clear(0, 0, 0, 1)
    mesh.draw(count=18, first=18)
    half = np.frombuffer(fbo.read(components=3), dtype=np.uint8).reshape(64, 64, 3)
    assert 0 < (half.sum(axis=2) > 0).sum() <= (full.sum(axis=2) > 0).sum()


def test_msaa_framebuffer(ctx):
    fbo = ctx.framebuffer(ctx.renderbuffer((64, 64), samples=4), ctx.depth_renderbuffer((64, 64), samples=4))
    assert fbo.samples == 4
    assert ctx.version_code >= 330
    assert moderngl.TRIANGLES == 4
