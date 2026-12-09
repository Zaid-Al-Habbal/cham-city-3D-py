"""Entry point: ``uv run cham-city``."""

from __future__ import annotations

import argparse


def main() -> None:
    parser = argparse.ArgumentParser(prog="cham-city", description="Cham City 3D (Python port)")
    parser.add_argument("--frames", type=int, default=None, help="exit after N frames (for smoke tests)")
    args = parser.parse_args()

    from .app import run

    run(max_frames=args.frames)


if __name__ == "__main__":
    main()
