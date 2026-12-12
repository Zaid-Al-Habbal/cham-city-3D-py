"""The mall scene: instance transforms and generators for every object."""

from __future__ import annotations

from importlib import import_module

from .areas import AREAS
from .builder import SceneBuilder


def build_scene() -> SceneBuilder:
    """Run every area module in the order the C++ constructor did."""
    scene = SceneBuilder()
    for name in AREAS:
        import_module(f".{name}", __package__).build(scene)
    return scene


__all__ = ["SceneBuilder", "build_scene"]
