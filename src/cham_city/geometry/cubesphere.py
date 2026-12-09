"""Cube-based sphere (a cube when ``subdivision == 1``).

Port of ``Cubesphere.cpp`` by Song Ho Ahn (https://www.songho.ca/opengl/gl_sphere.html).
The radius is the circumscribed radius, so a cube of side ``s`` needs
``radius = s * sqrt(3) / 2``. Vertex and index order match the C++ output
exactly, because the scene draws sub-ranges of the index buffer.
"""

from __future__ import annotations

import math

from .data import Geometry, face_normal, pack

_DEG2RAD = math.pi / 180.0

Vec3 = tuple[float, float, float]

# How the +X face is turned into the other five: (-X, +Y, -Y, +Z, -Z).
_FACE_MAPS = (
    lambda v: (-v[0], v[1], -v[2]),
    lambda v: (-v[2], v[0], -v[1]),
    lambda v: (-v[2], -v[0], v[1]),
    lambda v: (-v[2], v[1], v[0]),
    lambda v: (v[2], v[1], -v[0]),
)


def _unit_positive_x(points_per_row: int) -> list[Vec3]:
    """Unit-sphere points of the +X face, row by row."""
    out: list[Vec3] = []
    last = points_per_row - 1
    for i in range(points_per_row):
        a2 = _DEG2RAD * (45.0 - 90.0 * i / last)
        n2 = (-math.sin(a2), math.cos(a2), 0.0)
        for j in range(points_per_row):
            a1 = _DEG2RAD * (-45.0 + 90.0 * j / last)
            n1 = (-math.sin(a1), 0.0, -math.cos(a1))
            v = (
                n1[1] * n2[2] - n1[2] * n2[1],
                n1[2] * n2[0] - n1[0] * n2[2],
                n1[0] * n2[1] - n1[1] * n2[0],
            )
            scale = 1.0 / math.sqrt(v[0] ** 2 + v[1] ** 2 + v[2] ** 2)
            out.append((v[0] * scale, v[1] * scale, v[2] * scale))
    return out


def _scaled(v: Vec3, s: float) -> Vec3:
    return v[0] * s, v[1] * s, v[2] * s


def cubesphere(radius: float = 1.0, subdivision: int = 3, smooth: bool = True) -> Geometry:
    """Build a cubesphere with 6 faces of ``subdivision`` x ``subdivision`` quads."""
    subdivision = max(1, int(subdivision))
    n = subdivision + 1
    last = n - 1
    unit = _unit_positive_x(n)

    pos: list[Vec3] = []
    nor: list[Vec3] = []
    tex: list[tuple[float, float]] = []
    idx: list[int] = []

    if smooth:
        for i in range(n):
            t = i / last
            for j in range(n):
                u = unit[i * n + j]
                pos.append(_scaled(u, radius))
                nor.append(u)
                tex.append((j / last, t))
        for i in range(last):
            for j in range(last):
                k1 = i * n + j
                k2 = k1 + n
                idx += [k1, k2, k1 + 1, k1 + 1, k2, k2 + 1]
    else:
        k = 0
        for i in range(last):
            t_top, t_bottom = i / last, (i + 1) / last
            for j in range(last):
                v1, v2 = unit[i * n + j], unit[(i + 1) * n + j]
                v3, v4 = unit[i * n + j + 1], unit[(i + 1) * n + j + 1]
                normal = face_normal(v1, v2, v3)
                s_left, s_right = j / last, (j + 1) / last
                pos += [_scaled(v, radius) for v in (v1, v2, v3, v4)]
                nor += [normal] * 4
                tex += [(s_left, t_top), (s_left, t_bottom), (s_right, t_top), (s_right, t_bottom)]
                idx += [k, k + 1, k + 2, k + 2, k + 1, k + 3]
                k += 4

    face_vertices, face_indices = len(pos), len(idx)
    base_pos, base_nor, base_tex, base_idx = list(pos), list(nor), list(tex), list(idx)
    for face, mapping in enumerate(_FACE_MAPS, start=1):
        pos += [mapping(v) for v in base_pos]
        nor += [mapping(v) for v in base_nor]
        tex += base_tex
        idx += [i + face * face_vertices for i in base_idx]
    assert len(idx) == 6 * face_indices
    return pack(pos, nor, tex, idx)
