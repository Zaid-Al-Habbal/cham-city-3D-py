"""Convert ``ResourceManager::setTextures()`` into a Python table and report format mismatches.

Usage::

    python tools/port_textures.py --cpp-root /path/to/cham-city-3D
"""

from __future__ import annotations

import argparse
import re
from pathlib import Path

from PIL import Image

ENTRY = re.compile(
    r'textures\[(\w+)\] ?= ?TextureManager\("\.\./resources/([^"]+)", ?GL_TEXTURE_2D, ?GL_TEXTURE(\d), ?GL_(RGBA?|RED|RG), ?GL_UNSIGNED_BYTE\);'
)
CHANNELS = {"RGB": 3, "RGBA": 4, "RED": 1, "RG": 2}


def main() -> None:
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("--cpp-root", type=Path, required=True)
    parser.add_argument("--out", type=Path, default=Path("src/cham_city/render/texture_table.py"))
    parser.add_argument("--assets", type=Path, default=Path("assets"))
    args = parser.parse_args()

    source = (args.cpp_root / "src/App/ResourceManager.cpp").read_text().splitlines()
    flip = False
    rows = []
    for number, line in enumerate(source, 1):
        if "stbi_set_flip_vertically_on_load" in line:
            flip = "true" in line
            continue
        if "TextureManager(" in line and line.strip().startswith("textures["):
            m = ENTRY.search(line)
            if not m:
                raise SystemExit(f"line {number}: cannot parse {line.strip()!r}")
            rows.append((m[1], m[2], int(m[3]), m[4], flip))
    print(f"{len(rows)} textures")

    mismatches = []
    for name, rel, _slot, fmt, _ in rows:
        path = args.cpp_root / "resources" / rel
        with Image.open(path) as img:
            actual = len(img.getbands())
            mode = img.mode
        if actual != CHANNELS[fmt]:
            mismatches.append((name, rel, fmt, mode))
    for name, rel, fmt, mode in mismatches:
        print(f"MISMATCH {name}: declared {fmt}, file is {mode} ({rel})")
    print(f"{len(mismatches)} declared-format mismatches")

    lines = [
        '"""Texture table (generated from ResourceManager.cpp by tools/port_textures.py)."""',
        "",
        "from __future__ import annotations",
        "",
        "from typing import NamedTuple",
        "",
        "from ..scene import names as n",
        "",
        "",
        "class TextureSpec(NamedTuple):",
        "    path: str  # relative to assets/",
        "    slot: int  # texture unit the C++ bound it to",
        "    flip: bool  # flipped vertically on load (stbi flag at that point)",
        "    declared: str  # pixel format the C++ declared for the upload",
        "",
        "",
        "TEXTURES: dict[str, TextureSpec] = {",
    ]
    for name, rel, slot, fmt, flip in rows:
        lines.append(f'    n.{name}: TextureSpec("{rel}", {slot}, {flip}, "{fmt}"),')
    lines.append("}")
    args.out.write_text("\n".join(lines) + "\n")
    print(f"wrote {args.out}")


if __name__ == "__main__":
    main()
