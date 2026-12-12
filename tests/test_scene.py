"""The Python scene must match what the original C++ ``Scene::Scene()`` produced.

``tests/data/scene_dump.json.gz`` was written by running the real C++ constructor (with the GPU
classes stubbed out): every instance matrix, the final vertex data checksum and instance list of
every draw buffer, and every ``threeDmodelBuffers`` upload in call order.
"""

from __future__ import annotations

import gzip
import importlib.util
import json
from pathlib import Path

import numpy as np
import pytest

from cham_city.geometry.data import Geometry
from cham_city.scene import build_scene

DATA = Path(__file__).parent / "data" / "scene_dump.json.gz"
ROOT = Path(__file__).parents[1]


@pytest.fixture(scope="module")
def dump() -> dict:
    with gzip.open(DATA, "rt") as fh:
        return json.load(fh)


@pytest.fixture(scope="module")
def scene():
    return build_scene()


def flat(matrices) -> np.ndarray:
    """Column-major (OpenGL order) float array of shape (n, 16)."""
    if not len(matrices):
        return np.zeros((0, 16), dtype=np.float32)
    return np.asarray([np.asarray(m.to_list(), dtype=np.float32).reshape(-1) for m in matrices])


def close(a, b) -> None:
    np.testing.assert_allclose(a, np.asarray(b, dtype=np.float32).reshape(np.shape(a)), rtol=2e-5, atol=2e-3)


def test_instance_lists_match(scene, dump) -> None:
    assert sorted(scene.models) == sorted(dump["models"])
    for name, expected in dump["models"].items():
        got = flat(scene.models[name])
        assert got.shape[0] == len(expected), name
        close(got, expected)


def test_total_instance_count(scene, dump) -> None:
    assert sum(len(v) for v in scene.models.values()) == sum(len(v) for v in dump["models"].values()) == 3781


def test_draw_buffers_match(scene, dump) -> None:
    assert sorted(scene.buffers) == sorted(dump["buffers"])
    for name, expected in dump["buffers"].items():
        buf = scene.buffers[name]
        geometry: Geometry = buf.geometry
        floats = geometry.vertices.reshape(-1).astype(np.float64)
        assert floats.size == expected["floats"], name
        weights = (np.arange(floats.size) % 97) + 1
        assert floats.sum() == pytest.approx(expected["sum"], rel=1e-4, abs=1e-2), name
        assert float((floats * weights).sum()) == pytest.approx(expected["wsum"], rel=1e-4, abs=1e-1), name
        got = flat(buf.instances)
        assert got.shape[0] == len(expected["instances"]), name
        close(got, expected["instances"])


def test_model_uploads_match_in_order(scene, dump) -> None:
    assert len(scene.model_calls) == len(dump["model_calls"])
    for (name, instances), expected in zip(scene.model_calls, dump["model_calls"], strict=True):
        got = flat(instances)
        assert got.shape[0] == len(expected), name
        close(got, expected)


def test_model_files_match_the_bake_table(scene, dump) -> None:
    spec = importlib.util.spec_from_file_location("model_table", ROOT / "tools" / "model_table.py")
    table = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(table)
    by_path = {f"../resources/objects/{rel}": name for name, rel in table.MODELS.items()}
    assert set(scene.model_files) == set(dump["model_files"])
    for name, path in dump["model_files"].items():
        assert scene.model_files[name] == by_path[path], name
