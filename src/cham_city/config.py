"""Constants shared across the app (values taken from the C++ project)."""

from __future__ import annotations

import os
from pathlib import Path

WINDOW_SIZE = (800, 600)
MSAA_SAMPLES = 4
TARGET_FPS = 60
GL_VERSION = (3, 3)

NEAR_PLANE = 2.0
FAR_PLANE = 30000.0
FOV_DEGREES = 45.0

ROOT = Path(__file__).resolve().parents[2]
SHADER_DIR = Path(__file__).resolve().parent / "shaders"  # ships inside the package
# Textures, models and audio are not part of the wheel; they are found in a clone of the repository, or
# in the folder named by CHAM_CITY_ASSETS.
ASSET_DIR = Path(os.environ.get("CHAM_CITY_ASSETS", ROOT / "assets"))

# Camera
START_POSITION = (10186.6, -371.344, -12936.1)
YAW = -90.0
PITCH = 0.0
SPEED = 1200.5
RUN_MULTIPLIER = 2.0
SENSITIVITY = 0.1
