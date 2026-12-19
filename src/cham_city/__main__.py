"""Entry point: ``uv run cham-city``."""

from __future__ import annotations

import argparse
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser(prog="cham-city", description="Cham City 3D (Python port)")
    parser.add_argument("--frames", type=int, default=None, help="exit after N frames (smoke tests)")
    parser.add_argument(
        "--screenshot", type=Path, default=None, help="save the last frame to this PNG (needs --frames)"
    )
    parser.add_argument("--night", action="store_true", help="start at night")
    parser.add_argument("--drive", action="store_true", help="start in driving mode (Enter toggles it)")
    parser.add_argument("--no-audio", action="store_true", help="run silently")
    parser.add_argument("--camera", type=float, nargs="+", metavar="V", help="start at X Y Z [YAW PITCH]")
    parser.add_argument(
        "--correct-specular", action="store_true", help="bind the specular maps (the original does not)"
    )
    parser.add_argument("--no-mouse-capture", action="store_true", help="leave the mouse alone (debugging)")
    args = parser.parse_args()
    if args.camera and len(args.camera) not in (3, 5):
        parser.error("--camera takes 3 values (X Y Z) or 5 (X Y Z YAW PITCH)")

    from .app import Options, run

    run(
        Options(
            max_frames=args.frames,
            screenshot=args.screenshot,
            night=args.night,
            drive=args.drive,
            audio=not args.no_audio,
            camera=tuple(args.camera) if args.camera else None,
            correct_specular=args.correct_specular,
            capture_mouse=not args.no_mouse_capture and args.screenshot is None,
        )
    )


if __name__ == "__main__":
    main()
