"""Shader, texture and model loading (port of ``ResourceManager`` and the scene buffer uploads)."""

from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import moderngl
from PIL import Image

from ..config import ASSET_DIR
from ..gfx.mesh import Mesh
from ..gfx.model import Model
from ..gfx.shader import Shader
from ..gfx.texture import load_cubemap
from ..scene.builder import SceneBuilder
from .texture_table import TEXTURES, TextureSpec


def _decode(spec: TextureSpec, root: Path) -> tuple[tuple[int, int], bytes]:
    with Image.open(root / spec.path) as img:
        img = img.convert("RGBA")
        if spec.flip:
            img = img.transpose(Image.Transpose.FLIP_TOP_BOTTOM)
        return img.size, img.tobytes()


def load_textures(
    ctx: moderngl.Context, root: Path = ASSET_DIR, workers: int = 8
) -> dict[str, moderngl.Texture]:
    """Decode every texture in a thread pool (Pillow releases the GIL), then upload on this thread.

    The C++ declared a pixel format per texture that sometimes disagreed with the file (grey images
    uploaded as RGB, for instance). Pillow converts everything to RGBA, so those files now load
    correctly.
    """
    names = list(TEXTURES)
    textures: dict[str, moderngl.Texture] = {}
    batch = workers * 2  # bounded batches keep the decoded pixels of at most a few textures in memory
    with ThreadPoolExecutor(max_workers=workers) as pool:
        for start in range(0, len(names), batch):
            chunk = names[start : start + batch]
            for name, (size, data) in zip(
                chunk, pool.map(lambda n: _decode(TEXTURES[n], root), chunk), strict=True
            ):
                tex = ctx.texture(size, 4, data)
                tex.repeat_x = tex.repeat_y = True
                tex.build_mipmaps()
                tex.filter = (moderngl.LINEAR_MIPMAP_LINEAR, moderngl.NEAREST)
                textures[name] = tex
    return textures


def load_shaders(ctx: moderngl.Context) -> dict[str, Shader]:
    return {
        "ref": Shader(ctx, "reflectionShader.vs", "reflectionShader.fs"),
        "main": Shader(ctx, "mainShader.vs", "mainShader.fs"),
        "skybox": Shader(ctx, "skybox.vs", "skybox.fs"),
    }


def load_mall_cubemap(ctx: moderngl.Context, root: Path = ASSET_DIR) -> moderngl.TextureCube:
    base = root / "objects" / "Mall Cubemap"
    return load_cubemap(
        ctx, [base / f"{face}.jpg" for face in ("right", "left", "top", "bottom", "front", "back")]
    )


def upload_scene(
    ctx: moderngl.Context, scene: SceneBuilder, root: Path = ASSET_DIR
) -> tuple[dict[str, Mesh], dict[str, Model]]:
    """Create GPU meshes for every ``*Buffers`` call and GPU models for every 3D model."""
    meshes: dict[str, Mesh] = {}
    for name, buf in scene.buffers.items():
        mesh = Mesh(ctx, None, buf.geometry)
        mesh.set_instances(buf.instances)
        meshes[name] = mesh
    models: dict[str, Model] = {}
    for name, buf in scene.model_data.items():
        model = Model(ctx, None, root / "models" / f"{buf.model_file}.glb")
        model.set_instances(buf.instances)
        models[name] = model
    return meshes, models
