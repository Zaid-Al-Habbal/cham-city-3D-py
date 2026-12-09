"""Compare the Python generators with output dumped from the C++ originals."""

from __future__ import annotations

import gzip
import json
import re
from pathlib import Path

import numpy as np
import pytest

from cham_city.geometry import Geometry, cone, cubesphere, cylinder, torus

DATA = Path(__file__).parent / "data" / "generators.jsonl.gz"
FACTORIES = {"Cubesphere": cubesphere, "Cylinder": cylinder, "Cone": cone, "Torus": torus}


def _load() -> list[dict]:
    with gzip.open(DATA, "rt") as fh:
        return [json.loads(line) for line in fh]


def _parse_args(expr: str) -> list:
    py = re.sub(r"(\d+(?:\.\d+)?)f\b", r"\1", expr)
    py = py.replace("false", "False").replace("true", "True")
    return list(eval(f"({py},)", {"__builtins__": {}}, {}))  # noqa: S307 - trusted test data


CASES = _load()


@pytest.mark.parametrize(
    "case", CASES, ids=lambda c: f"{c['kind']}({c['args']}){'-rev' if c['reversed'] else ''}"
)
def test_matches_cpp(case: dict) -> None:
    geometry: Geometry = FACTORIES[case["kind"]](*_parse_args(case["args"]))
    if case["reversed"]:
        geometry = geometry.reversed()
    expected_v = np.asarray(case["interleaved"], dtype=np.float32).reshape(-1, 8)
    expected_i = np.asarray(case["indices"], dtype=np.uint32)
    assert geometry.vertices.shape == expected_v.shape
    np.testing.assert_array_equal(geometry.indices, expected_i)
    np.testing.assert_allclose(geometry.vertices, expected_v, rtol=1e-5, atol=1e-3)


def test_reverse_is_involution() -> None:
    g = cubesphere(10.0, 3, False)
    back = g.reversed().reversed()
    np.testing.assert_array_equal(back.vertices, g.vertices)
    np.testing.assert_array_equal(back.indices, g.indices)


def test_known_counts() -> None:
    assert (cubesphere(1, 1, False).vertex_count, cubesphere(1, 1, False).index_count) == (24, 36)
    assert (cylinder(1, 1, 1, 36, 1, True).vertex_count, cylinder(1, 1, 1, 36, 1, True).index_count) == (
        148,
        432,
    )
    assert cone(90, 72, 4, 1, False, 2).vertex_count == 21
    assert torus(1, 0.5, 24, 18, True).vertex_count == 475
