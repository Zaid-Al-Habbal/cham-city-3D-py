"""Torus with optional flat shading.

Port of ``Torus.cpp`` by Song Ho Ahn (https://www.songho.ca/opengl/gl_torus.html).
Built around the Z axis, then rotated to ``up_axis`` (X=1, Y=2, Z=3).
"""

from __future__ import annotations

import math

from .data import Geometry, change_up_axis, face_normal, pack

Vec3 = tuple[float, float, float]

MIN_SECTOR_COUNT = 3
MIN_SIDE_COUNT = 2


def torus(
    major_radius: float = 1.0,
    minor_radius: float = 0.5,
    sectors: int = 36,
    sides: int = 18,
    smooth: bool = True,
    up_axis: int = 3,
) -> Geometry:
    """Build a torus ring of ``sectors`` around the axis and ``sides`` around the tube."""
    if major_radius <= 0 or minor_radius <= 0:
        raise ValueError("radii must be positive")
    sectors = max(sectors, MIN_SECTOR_COUNT)
    sides = max(sides, MIN_SIDE_COUNT)
    if up_axis < 1 or up_axis > 3:
        up_axis = 3
    sector_step = 2 * math.pi / sectors
    side_step = 2 * math.pi / sides

    pos: list[Vec3] = []
    nor: list[Vec3] = []
    tex: list[tuple[float, float]] = []
    idx: list[int] = []

    if smooth:
        inv = 1.0 / minor_radius
        for i in range(sides + 1):
            side_angle = math.pi - i * side_step  # from pi down to -pi
            xy = minor_radius * math.cos(side_angle)
            z = minor_radius * math.sin(side_angle)
            for j in range(sectors + 1):
                sector_angle = j * sector_step
                x = xy * math.cos(sector_angle)
                y = xy * math.sin(sector_angle)
                nor.append((x * inv, y * inv, z * inv))
                pos.append(
                    (x + major_radius * math.cos(sector_angle), y + major_radius * math.sin(sector_angle), z)
                )
                tex.append((j / sectors, i / sides))
        for i in range(sides):
            k1 = i * (sectors + 1)
            k2 = k1 + sectors + 1
            for _ in range(sectors):
                idx += [k1, k2, k1 + 1, k1 + 1, k2, k2 + 1]
                k1 += 1
                k2 += 1
    else:
        grid: list[tuple[float, float, float, float, float]] = []
        for i in range(sides + 1):
            side_angle = math.pi - i * side_step
            xy = major_radius + minor_radius * math.cos(side_angle)
            z = minor_radius * math.sin(side_angle)
            for j in range(sectors + 1):
                sector_angle = j * sector_step
                grid.append(
                    (xy * math.cos(sector_angle), xy * math.sin(sector_angle), z, j / sectors, i / sides)
                )
        index = 0
        for i in range(sides):
            vi1 = i * (sectors + 1)
            vi2 = (i + 1) * (sectors + 1)
            for _ in range(sectors):
                v1, v2, v3, v4 = grid[vi1], grid[vi2], grid[vi1 + 1], grid[vi2 + 1]
                normal = face_normal(v1[:3], v2[:3], v3[:3])
                for v in (v1, v2, v3, v4):
                    pos.append(v[:3])
                    tex.append((v[3], v[4]))
                    nor.append(normal)
                idx += [index, index + 1, index + 2, index + 2, index + 1, index + 3]
                index += 4
                vi1 += 1
                vi2 += 1

    if up_axis != 3:
        pos, nor = change_up_axis(pos, nor, 3, up_axis)
    return pack(pos, nor, tex, idx)
