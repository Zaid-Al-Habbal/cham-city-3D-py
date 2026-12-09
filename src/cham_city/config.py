"""Constants shared across the app (values taken from the C++ project)."""

from __future__ import annotations

from pathlib import Path

WINDOW_SIZE = (800, 600)
MSAA_SAMPLES = 4
TARGET_FPS = 60
GL_VERSION = (3, 3)

NEAR_PLANE = 0.1
FAR_PLANE = 100000.0
FOV_DEGREES = 45.0

ROOT = Path(__file__).resolve().parents[2]
SHADER_DIR = ROOT / "shaders"
ASSET_DIR = ROOT / "assets"

# Camera
START_POSITION = (0.0, 0.0, 0.0)
YAW = -90.0
PITCH = 0.0
SPEED = 1200.5
RUN_MULTIPLIER = 2.0
SENSITIVITY = 0.1
