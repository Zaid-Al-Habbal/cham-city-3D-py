"""3D sound placement: distance attenuation and stereo panning (what irrKlang did for the original)."""

from __future__ import annotations

import math

Vec = tuple[float, float, float]
SQRT2 = math.sqrt(2.0)


def _sub(a: Vec, b: Vec) -> Vec:
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2])


def _dot(a: Vec, b: Vec) -> float:
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def _cross(a: Vec, b: Vec) -> Vec:
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def attenuation(distance: float, min_distance: float, rolloff: float = 1.0) -> float:
    """Full volume inside ``min_distance``, then ``min / (min + rolloff * (d - min))`` (inverse distance)."""
    if distance <= min_distance:
        return 1.0
    return min_distance / (min_distance + rolloff * (distance - min_distance))


def pan_gains(pan: float) -> tuple[float, float]:
    """Constant-power pan, -1 = left, +1 = right. The centre keeps both channels at 1."""
    angle = (max(-1.0, min(1.0, pan)) + 1.0) * math.pi / 4.0
    return min(1.0, SQRT2 * math.cos(angle)), min(1.0, SQRT2 * math.sin(angle))


def spatial_gains(
    listener: Vec, front: Vec, up: Vec, source: Vec, min_distance: float, rolloff: float = 1.0
) -> tuple[float, float]:
    """Left and right volume (0 to 1) of a sound at ``source`` heard by a listener.

    The world is right-handed (OpenGL), so the listener's right is ``front x up``. irrKlang assumes a
    left-handed world, which swaps the channels for the right-handed positions the C++ passes it;
    that is not reproduced (see CHANGES.md).
    """
    to_source = _sub(source, listener)
    distance = math.sqrt(_dot(to_source, to_source))
    gain = attenuation(distance, min_distance, rolloff)
    right = _cross(front, up)
    right_len = math.sqrt(_dot(right, right))
    if distance < 1e-6 or right_len < 1e-9:
        pan = 0.0
    else:
        pan = _dot(to_source, right) / (distance * right_len)
    left, right_gain = pan_gains(pan)
    return gain * left, gain * right_gain
