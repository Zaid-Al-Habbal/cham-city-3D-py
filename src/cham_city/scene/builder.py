"""Scene data container: what ``Scene::Scene()`` filled in, without any GPU calls.

The C++ constructor created generators, appended instance matrices to ``models[name]`` and
uploaded buffers as it went. Here the buffer calls take a *snapshot* of the geometry and the
instance matrices at that moment (later changes do not alter it, as with a GPU upload), so the
whole scene can be built and checked without an OpenGL context.
"""

from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass, field

import numpy as np
from pyglm import glm

from ..geometry import Geometry
from ..geometry.data import STRIDE_FLOATS

# Unit quad used by ``squareBuffers`` (position, normal, uv), copied from Scene.cpp.
SQUARE = Geometry(
    np.array(
        [
            [0.5, 0.5, 0.0, 0.0, 0.0, 1.0, 1.0, 1.0],
            [0.5, -0.5, 0.0, 0.0, 0.0, 1.0, 1.0, 0.0],
            [-0.5, -0.5, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0],
            [-0.5, 0.5, 0.0, 0.0, 0.0, 1.0, 0.0, 1.0],
        ],
        dtype=np.float32,
    ).reshape(-1, STRIDE_FLOATS),
    np.array([0, 1, 3, 1, 2, 3], dtype=np.uint32),
)


EMPTY = Geometry(np.zeros((0, STRIDE_FLOATS), dtype=np.float32), np.zeros(0, dtype=np.uint32))


class GeneratorMap(dict[str, Geometry]):
    """``cubes[name]`` and friends. Like ``unordered_map::operator[]``, an unknown name gives an
    empty generator (the C++ default-constructs one) instead of an error; it is not stored."""

    def __missing__(self, key: str) -> Geometry:
        return EMPTY


@dataclass(frozen=True)
class DrawBuffer:
    """Geometry plus instance matrices as uploaded by one ``*Buffers(name)`` call."""

    kind: str
    geometry: Geometry
    instances: tuple[glm.mat4, ...]


@dataclass(frozen=True)
class ModelBuffer:
    """Instance matrices uploaded for a baked 3D model (``threeDmodelBuffers``)."""

    model_file: str
    instances: tuple[glm.mat4, ...]


@dataclass
class SceneBuilder:
    cubes: dict[str, Geometry] = field(default_factory=GeneratorMap)
    cylinders: dict[str, Geometry] = field(default_factory=GeneratorMap)
    cones: dict[str, Geometry] = field(default_factory=GeneratorMap)
    toruses: dict[str, Geometry] = field(default_factory=GeneratorMap)
    models: defaultdict[str, list[glm.mat4]] = field(default_factory=lambda: defaultdict(list))
    model_files: dict[str, str] = field(default_factory=dict)
    buffers: dict[str, DrawBuffer] = field(default_factory=dict)
    model_data: dict[str, ModelBuffer] = field(default_factory=dict)
    model_calls: list[tuple[str, tuple[glm.mat4, ...]]] = field(
        default_factory=list
    )  # every model_buffers call
    # ``appModel`` / ``curModel`` were locals of the C++ constructor; a few areas continue from them.
    m: glm.mat4 = field(default_factory=lambda: glm.mat4(1.0))
    cur: glm.mat4 = field(default_factory=lambda: glm.mat4(1.0))

    # --- instance lists -------------------------------------------------------------
    def resize_instances(self, name: str, count: int) -> None:
        """``std::vector::resize``: truncate, or pad with zero matrices (slots filled later)."""
        items = self.models[name]
        del items[count:]
        items.extend(glm.mat4(0.0) for _ in range(count - len(items)))

    # --- buffer snapshots -----------------------------------------------------------
    def _snapshot(self, kind: str, name: str, geometry: Geometry) -> None:
        self.buffers[name] = DrawBuffer(kind, geometry, tuple(self.models[name]))

    def cube_buffers(self, name: str) -> None:
        self._snapshot("cube", name, self.cubes[name])

    def cylinder_buffers(self, name: str) -> None:
        self._snapshot("cylinder", name, self.cylinders[name])

    def cone_buffers(self, name: str) -> None:
        self._snapshot("cone", name, self.cones[name])

    def torus_buffers(self, name: str) -> None:
        self._snapshot("torus", name, self.toruses[name])

    def square_buffers(self, name: str) -> None:
        self._snapshot("square", name, SQUARE)

    # --- baked 3D models ------------------------------------------------------------
    def load_model(self, name: str, model_file: str) -> None:
        self.model_files[name] = model_file

    def model_buffers(self, name: str) -> None:
        instances = tuple(self.models[name])
        self.model_data[name] = ModelBuffer(self.model_files[name], instances)
        self.model_calls.append((name, instances))
