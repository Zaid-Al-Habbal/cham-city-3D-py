"""2D texture and cubemap loading (Pillow).

Mirrors ``TextureManager``: RGBA upload, REPEAT wrapping, trilinear minification and
nearest magnification. The C++ loader flipped images vertically for every texture
loaded before the logo and not for the rest; ``flip`` carries that choice.
"""

from __future__ import annotations

from pathlib import Path

import moderngl
from PIL import Image


def load_texture(ctx: moderngl.Context, path: str | Path, *, flip: bool = True) -> moderngl.Texture:
    with Image.open(path) as img:
        img = img.convert("RGBA")
        if flip:
            img = img.transpose(Image.Transpose.FLIP_TOP_BOTTOM)
        tex = ctx.texture(img.size, 4, img.tobytes())
    tex.repeat_x = tex.repeat_y = True
    tex.build_mipmaps()
    tex.filter = (moderngl.LINEAR_MIPMAP_LINEAR, moderngl.NEAREST)
    tex.anisotropy = 1.0
    return tex


def solid_texture(ctx: moderngl.Context, rgba: tuple[int, int, int, int]) -> moderngl.Texture:
    """1x1 texture, handy for tests and fallbacks."""
    tex = ctx.texture((1, 1), 4, bytes(rgba))
    tex.filter = (moderngl.NEAREST, moderngl.NEAREST)
    return tex


def load_cubemap(ctx: moderngl.Context, faces: list[str | Path]) -> moderngl.TextureCube:
    """Load six faces in the order +X, -X, +Y, -Y, +Z, -Z (not flipped)."""
    if len(faces) != 6:
        raise ValueError("a cubemap needs exactly 6 faces")
    images = [Image.open(p).convert("RGB") for p in faces]
    size = images[0].size
    data = b"".join(img.resize(size).tobytes() if img.size != size else img.tobytes() for img in images)
    tex = ctx.texture_cube(size, 3, data)
    tex.filter = (moderngl.LINEAR, moderngl.LINEAR)
    return tex
