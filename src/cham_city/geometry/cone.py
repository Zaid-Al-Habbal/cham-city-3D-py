"""Cone with optional flat shading.

Port of ``Cone.cpp`` by Song Ho Ahn (https://www.songho.ca/opengl/gl_cylinder.html).
Built with Z up, apex at ``+height / 2``, then rotated to ``up_axis``.
"""

from __future__ import annotations

import math

from .cylinder import MIN_SECTOR_COUNT, MIN_STACK_COUNT, append_caps, unit_circle
from .data import Geometry, change_up_axis, face_normal, pack

Vec3 = tuple[float, float, float]


def cone(
    base_radius: float = 1.0,
    height: float = 1.0,
    sectors: int = 36,
    stacks: int = 1,
    smooth: bool = True,
    up_axis: int = 3,
) -> Geometry:
    """Build a cone: side quads followed by the base cap."""
    if base_radius <= 0 or height <= 0:
        raise ValueError("radius and height must be positive")
    sectors = max(sectors, MIN_SECTOR_COUNT)
    stacks = max(stacks, MIN_STACK_COUNT)
    if up_axis < 1 or up_axis > 3:
        up_axis = 3
    circle = unit_circle(sectors)

    def ring(i: int) -> tuple[float, float, float]:
        z = -(height * 0.5) + i / stacks * height
        return z, base_radius * (1.0 - i / stacks), 1.0 - i / stacks

    pos: list[Vec3] = []
    nor: list[Vec3] = []
    tex: list[tuple[float, float]] = []
    idx: list[int] = []

    if smooth:
        step = 2 * math.pi / sectors
        z_angle = math.atan2(base_radius, height)
        x0, z0 = math.cos(z_angle), math.sin(z_angle)
        for i in range(stacks + 1):
            z, radius, t = ring(i)
            for j, (x, y) in enumerate(circle):
                pos.append((x * radius, y * radius, z))
                nor.append((math.cos(j * step) * x0, math.sin(j * step) * x0, z0))
                tex.append((j / sectors, t))
        base_center = len(pos)
        append_caps(pos, nor, tex, [], circle, sectors, -height * 0.5, base_radius, bottom=True)
        for i in range(stacks):
            k1 = i * (sectors + 1)
            k2 = k1 + sectors + 1
            for _ in range(sectors):
                idx += [k1, k1 + 1, k2, k2, k1 + 1, k2 + 1]
                k1 += 1
                k2 += 1
        for i in range(sectors):
            k = base_center + 1 + i
            idx += [base_center, base_center + 1, k] if i == sectors - 1 else [base_center, k + 1, k]
    else:
        grid: list[tuple[float, float, float, float, float]] = []
        for i in range(stacks + 1):
            z, radius, t = ring(i)
            for j, (x, y) in enumerate(circle):
                grid.append((x * radius, y * radius, z, j / sectors, t))
        index = 0
        for i in range(stacks):
            vi1 = i * (sectors + 1)
            vi2 = (i + 1) * (sectors + 1)
            for _ in range(sectors):
                v1, v2, v3, v4 = grid[vi1], grid[vi2], grid[vi1 + 1], grid[vi2 + 1]
                normal = face_normal(v1[:3], v3[:3], v2[:3])
                for v in (v1, v2, v3, v4):
                    pos.append(v[:3])
                    tex.append((v[3], v[4]))
                    nor.append(normal)
                idx += [index, index + 2, index + 1, index + 1, index + 2, index + 3]
                index += 4
                vi1 += 1
                vi2 += 1
        append_caps(pos, nor, tex, idx, circle, sectors, -height * 0.5, base_radius, bottom=True)

    if up_axis != 3:
        pos, nor = change_up_axis(pos, nor, 3, up_axis)
    return pack(pos, nor, tex, idx)
