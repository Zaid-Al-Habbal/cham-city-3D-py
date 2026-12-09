"""GLB round trip, the model loader, and (when the C++ resources exist) a real bake."""

from __future__ import annotations

import os
from pathlib import Path

import numpy as np
import pytest
from pyglm import glm

from cham_city.geometry import cubesphere, torus
from cham_city.gfx.glb import BakedMesh, read_glb, write_glb
from cham_city.gfx.lighting import Lighting
from cham_city.gfx.model import Model
from cham_city.gfx.shader import Shader
from cham_city.gfx.texture import solid_texture


def _baked(geometry, name: str) -> BakedMesh:
    v = geometry.vertices
    return BakedMesh(name, v[:, 0:3].copy(), v[:, 3:6].copy(), v[:, 6:8].copy(), geometry.indices.copy(), 3)


def test_round_trip_keeps_order_and_data(tmp_path: Path) -> None:
    meshes = [_baked(cubesphere(1.0, 1, False), "box"), _baked(torus(1.0, 0.3, 12, 6, True), "ring")]
    path = tmp_path / "m.glb"
    write_glb(path, meshes)
    back = read_glb(path)
    assert [m.name for m in back] == ["box", "ring"]
    for a, b in zip(meshes, back, strict=True):
        np.testing.assert_array_equal(a.positions, b.positions)
        np.testing.assert_array_equal(a.normals, b.normals)
        np.testing.assert_array_equal(a.texcoords, b.texcoords)
        np.testing.assert_array_equal(a.indices, b.indices)
        assert b.material_index == 3
    assert back[0].geometry().vertices.shape[1] == 8


def test_read_rejects_garbage(tmp_path: Path) -> None:
    bad = tmp_path / "bad.glb"
    bad.write_bytes(b"not a glb file at all")
    with pytest.raises(ValueError):
        read_glb(bad)


def test_model_draws_all_meshes(ctx, tmp_path: Path) -> None:
    path = tmp_path / "two.glb"
    write_glb(path, [_baked(cubesphere(1.0, 1, False), "a"), _baked(cubesphere(1.0, 1, False), "b")])
    shader = Shader(ctx, "mainShader.vs", "mainShader.fs")
    fbo = ctx.simple_framebuffer((32, 32))
    fbo.use()
    shader.set("view", glm.lookAt(glm.vec3(0, 0, 5), glm.vec3(0), glm.vec3(0, 1, 0)))
    shader.set("projection", glm.perspective(glm.radians(45.0), 1.0, 0.1, 100.0))
    shader.set("textureCnt", 1.0)
    shader.set("alpha", 1.0)
    shader.set("texture_diffuse1", 0)
    shader.set("texture_specular1", 1)
    shader.set("viewPos", glm.vec3(0, 0, 5))
    shader.set("shininess", 32.0)
    Lighting().apply(shader)
    solid_texture(ctx, (255, 255, 255, 255)).use(0)
    solid_texture(ctx, (255, 255, 255, 255)).use(1)
    model = Model(ctx, shader.program, path)
    assert len(model.meshes) == 2
    model.set_instances([glm.mat4(1.0)])
    fbo.clear(0, 0, 0, 1)
    model.draw()
    assert np.frombuffer(fbo.read(components=3), dtype=np.uint8).max() > 0


CPP_OBJECTS = os.environ.get("CHAM_CITY_CPP_OBJECTS")


@pytest.mark.skipif(not CPP_OBJECTS, reason="set CHAM_CITY_CPP_OBJECTS to the C++ resources/objects dir")
def test_bake_real_model(tmp_path: Path) -> None:
    pytest.importorskip("assimp_py")
    import importlib.util

    spec = importlib.util.spec_from_file_location(
        "bake_models", Path(__file__).parents[1] / "tools" / "bake_models.py"
    )
    bake_models = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(bake_models)
    out = tmp_path / "bed.glb"
    count = bake_models.bake(Path(CPP_OBJECTS) / bake_models.MODELS["bed"], out)
    meshes = read_glb(out)
    assert count == len(meshes) == 1
    m = meshes[0]
    assert m.indices.max() < len(m.positions) and len(m.indices) % 3 == 0
    assert np.isfinite(m.positions).all() and np.isfinite(m.normals).all()
