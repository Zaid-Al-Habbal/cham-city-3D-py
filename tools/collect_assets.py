"""Copy every resource file the C++ sources reference into ``assets/``.

Scans the C++ code for string literals such as ``"../resources/textures/logo.png"`` and copies
the files that exist, keeping their path below ``resources/``. Model sources (.fbx/.obj/.gltf)
are skipped because ``bake_models.py`` turns them into GLB files instead.

Usage::

    python tools/collect_assets.py --cpp-root /path/to/cham-city-3D [--dry-run]
"""

from __future__ import annotations

import argparse
import re
import shutil
from pathlib import Path

LITERAL = re.compile(r'"\.\./resources/([^"]+)"')
MODEL_SUFFIXES = {".fbx", ".obj", ".gltf"}


def referenced(cpp_root: Path) -> set[str]:
    found: set[str] = set()
    for path in (cpp_root / "src").rglob("*"):
        if path.suffix in {".cpp", ".h", ".hpp"}:
            found.update(LITERAL.findall(path.read_text(errors="ignore")))
    return found


def main() -> int:
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("--cpp-root", type=Path, required=True)
    parser.add_argument("--out", type=Path, default=Path("assets"))
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument(
        "--include-audio",
        action="store_true",
        help="also copy audio/ (excluded by default: licensing is undecided)",
    )
    args = parser.parse_args()

    copied = missing = total_bytes = 0
    for rel in sorted(referenced(args.cpp_root)):
        if Path(rel).suffix.lower() in MODEL_SUFFIXES:
            continue
        if rel.startswith("audio/") and not args.include_audio:
            continue
        src = args.cpp_root / "resources" / rel
        if not src.is_file():
            print(f"MISSING {rel}")
            missing += 1
            continue
        total_bytes += src.stat().st_size
        copied += 1
        if not args.dry_run:
            dst = args.out / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)
    print(f"{copied} files, {total_bytes / 1e6:.1f} MB, {missing} missing")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
