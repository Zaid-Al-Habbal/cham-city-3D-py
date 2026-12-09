"""Plain vertex data produced by the geometry generators."""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np

STRIDE_FLOATS = 8  # position(3) + normal(3) + texcoord(2)


@dataclass(frozen=True)
class Geometry:
    """Interleaved vertices (position, normal, uv) and triangle indices.

    ``vertices`` has shape ``(N, 8)`` and dtype float32; ``indices`` has shape
    ``(M,)`` and dtype uint32, three entries per triangle. Both match the
    layout the C++ generators uploaded to the GPU.
    """

    vertices: np.ndarray
    indices: np.ndarray

    @property
    def vertex_count(self) -> int:
        return int(self.vertices.shape[0])

    @property
    def index_count(self) -> int:
        return int(self.indices.shape[0])

    def vertex_bytes(self) -> bytes:
        return np.ascontiguousarray(self.vertices, dtype=np.float32).tobytes()

    def index_bytes(self) -> bytes:
        return np.ascontiguousarray(self.indices, dtype=np.uint32).tobytes()

    def reversed(self) -> Geometry:
        """Return a copy with flipped normals and swapped winding.

        Mirrors ``reverseNormals()`` in the C++ generators: every normal is
        negated and the first and third index of each triangle are swapped.
        Applying it twice gives back the original geometry, which the C++
        scene relies on (it toggles the same cube several times).
        """
        vertices = self.vertices.copy()
        vertices[:, 3:6] *= -1.0
        indices = self.indices.reshape(-1, 3)[:, ::-1].reshape(-1).copy()
        return Geometry(vertices, indices)


def pack(
    positions: list[tuple[float, float, float]],
    normals: list[tuple[float, float, float]],
    texcoords: list[tuple[float, float]],
    indices: list[int],
) -> Geometry:
    """Interleave separate attribute lists into a :class:`Geometry`."""
    n = len(positions)
    verts = np.empty((n, STRIDE_FLOATS), dtype=np.float32)
    verts[:, 0:3] = np.asarray(positions, dtype=np.float64)
    verts[:, 3:6] = np.asarray(normals, dtype=np.float64)
    verts[:, 6:8] = np.asarray(texcoords, dtype=np.float64)
    return Geometry(verts, np.asarray(indices, dtype=np.uint32))


def face_normal(
    v1: tuple[float, float, float],
    v2: tuple[float, float, float],
    v3: tuple[float, float, float],
) -> tuple[float, float, float]:
    """Unit normal of triangle (v1, v2, v3); (0, 0, 0) for degenerate input."""
    ex1, ey1, ez1 = v2[0] - v1[0], v2[1] - v1[1], v2[2] - v1[2]
    ex2, ey2, ez2 = v3[0] - v1[0], v3[1] - v1[1], v3[2] - v1[2]
    nx = ey1 * ez2 - ez1 * ey2
    ny = ez1 * ex2 - ex1 * ez2
    nz = ex1 * ey2 - ey1 * ex2
    length = (nx * nx + ny * ny + nz * nz) ** 0.5
    if length > 1e-6:
        inv = 1.0 / length
        return nx * inv, ny * inv, nz * inv
    return 0.0, 0.0, 0.0


def change_up_axis(
    positions: list[tuple[float, float, float]],
    normals: list[tuple[float, float, float]],
    source: int,
    target: int,
) -> tuple[list[tuple[float, float, float]], list[tuple[float, float, float]]]:
    """Rotate positions and normals so the generator's up axis changes.

    Axes are numbered X=1, Y=2, Z=3. The generators always build with Z up and
    then call this with ``source=3``. Only positions and normals change; the
    winding is left alone, as in the C++ code.
    """
    tx, ty, tz = [1.0, 0.0, 0.0], [0.0, 1.0, 0.0], [0.0, 0.0, 1.0]
    if (source, target) == (1, 2):
        tx[0], tx[1], ty[0], ty[1] = 0.0, 1.0, -1.0, 0.0
    elif (source, target) == (1, 3):
        tx[0], tx[2], tz[0], tz[2] = 0.0, 1.0, -1.0, 0.0
    elif (source, target) == (2, 1):
        tx[0], tx[1], ty[0], ty[1] = 0.0, -1.0, 1.0, 0.0
    elif (source, target) == (2, 3):
        ty[1], ty[2], tz[1], tz[2] = 0.0, 1.0, -1.0, 0.0
    elif (source, target) == (3, 1):
        tx[0], tx[2], tz[0], tz[2] = 0.0, -1.0, 1.0, 0.0
    else:  # (3, 2), also the C++ fallback branch
        ty[1], ty[2], tz[1], tz[2] = 0.0, -1.0, 1.0, 0.0

    def apply(v: tuple[float, float, float]) -> tuple[float, float, float]:
        x, y, z = v
        return (
            tx[0] * x + ty[0] * y + tz[0] * z,
            tx[1] * x + ty[1] * y + tz[1] * z,
            tx[2] * x + ty[2] * y + tz[2] * z,
        )

    return [apply(p) for p in positions], [apply(n) for n in normals]
