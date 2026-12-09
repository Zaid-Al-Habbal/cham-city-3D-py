"""Cylinder and truncated cone with optional flat shading.

Port of ``Cylinder.cpp`` by Song Ho Ahn (https://www.songho.ca/opengl/gl_cylinder.html).
The shape is built with Z up and then rotated to ``up_axis`` (X=1, Y=2, Z=3).
Index order is side quads, base cap, top cap.
"""

from __future__ import annotations

import math

from .data import Geometry, change_up_axis, face_normal, pack

Vec3 = tuple[float, float, float]

MIN_SECTOR_COUNT = 2
MIN_STACK_COUNT = 1


def unit_circle(sectors: int) -> list[tuple[float, float]]:
    """Points of the unit circle, ``sectors + 1`` of them (last equals first)."""
    step = 2 * math.pi / sectors
    return [(math.cos(i * step), math.sin(i * step)) for i in range(sectors + 1)]


def _side_normals(base_radius: float, top_radius: float, height: float, sectors: int) -> list[Vec3]:
    step = 2 * math.pi / sectors
    z_angle = math.atan2(base_radius - top_radius, height)
    x0, z0 = math.cos(z_angle), math.sin(z_angle)
    return [(math.cos(i * step) * x0, math.sin(i * step) * x0, z0) for i in range(sectors + 1)]


def append_caps(
    pos: list[Vec3],
    nor: list[Vec3],
    tex: list[tuple[float, float]],
    idx: list[int],
    circle: list[tuple[float, float]],
    sectors: int,
    z: float,
    radius: float,
    *,
    bottom: bool,
) -> None:
    """Append one cap (center vertex + rim fan). Shared with the cone."""
    center = len(pos)
    pos.append((0.0, 0.0, z))
    nor.append((0.0, 0.0, -1.0 if bottom else 1.0))
    tex.append((0.5, 0.5))
    for x, y in circle[:sectors]:
        pos.append((x * radius, y * radius, z))
        nor.append((0.0, 0.0, -1.0 if bottom else 1.0))
        # The base mirrors u so the texture reads correctly from below.
        tex.append((-x * 0.5 + 0.5, -y * 0.5 + 0.5) if bottom else (x * 0.5 + 0.5, -y * 0.5 + 0.5))
    k = center + 1
    for i in range(sectors):
        last = i == sectors - 1
        if bottom:
            idx += [center, center + 1, k] if last else [center, k + 1, k]
        else:
            idx += [center, k, center + 1] if last else [center, k, k + 1]
        k += 1


def cylinder(
    base_radius: float = 1.0,
    top_radius: float = 1.0,
    height: float = 1.0,
    sectors: int = 36,
    stacks: int = 1,
    smooth: bool = True,
    up_axis: int = 3,
) -> Geometry:
    """Build a cylinder (or truncated cone when the radii differ)."""
    if base_radius <= 0 or top_radius <= 0 or height <= 0:
        raise ValueError("radii and height must be positive")
    sectors = max(sectors, MIN_SECTOR_COUNT)
    stacks = max(stacks, MIN_STACK_COUNT)
    if up_axis < 1 or up_axis > 3:
        up_axis = 3
    circle = unit_circle(sectors)

    def ring(i: int) -> tuple[float, float, float]:
        z = -(height * 0.5) + i / stacks * height
        radius = base_radius + i / stacks * (top_radius - base_radius)
        return z, radius, 1.0 - i / stacks

    pos: list[Vec3] = []
    nor: list[Vec3] = []
    tex: list[tuple[float, float]] = []
    idx: list[int] = []

    if smooth:
        side = _side_normals(base_radius, top_radius, height, sectors)
        for i in range(stacks + 1):
            z, radius, t = ring(i)
            for j, (x, y) in enumerate(circle):
                pos.append((x * radius, y * radius, z))
                nor.append(side[j])
                tex.append((j / sectors, t))
        # Cap vertices come before the side indices; indices stay side, base, top.
        base_center = len(pos)
        append_caps(pos, nor, tex, [], circle, sectors, -height * 0.5, base_radius, bottom=True)
        top_center = len(pos)
        append_caps(pos, nor, tex, [], circle, sectors, height * 0.5, top_radius, bottom=False)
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
        for i in range(sectors):
            k = top_center + 1 + i
            idx += [top_center, k, top_center + 1] if i == sectors - 1 else [top_center, k, k + 1]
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
        append_caps(pos, nor, tex, idx, circle, sectors, height * 0.5, top_radius, bottom=False)

    if up_axis != 3:
        pos, nor = change_up_axis(pos, nor, 3, up_axis)
    return pack(pos, nor, tex, idx)
