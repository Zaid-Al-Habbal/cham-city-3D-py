"""Footstep timing: a step at the 30th frame of walking, then every 31 frames, at any frame rate."""

from __future__ import annotations

from collections import defaultdict

import pygame
import pytest

from cham_city.controller import Controller


def walk(monkeypatch, dt: float, seconds: float, key=pygame.K_w) -> list[float]:
    pressed = defaultdict(bool, {key: True})
    monkeypatch.setattr(pygame.key, "get_pressed", lambda: pressed)
    controller = Controller()
    times, t = [], 0.0
    for _ in range(round(seconds / dt)):
        controller.process_input(dt)
        t += dt
        if controller.footstep:
            times.append(t)
    return times


@pytest.mark.parametrize("dt", [1 / 60, 1 / 30, 1 / 144])
def test_footsteps_follow_the_cpp_rhythm(monkeypatch, dt):
    times = walk(monkeypatch, dt, 3.0)
    assert times[0] == pytest.approx(0.5, abs=2 * dt)
    gaps = [b - a for a, b in zip(times, times[1:], strict=False)]
    assert all(g == pytest.approx(31 / 60, abs=2 * dt) for g in gaps)


def test_no_footsteps_without_movement(monkeypatch):
    pressed = defaultdict(bool)
    monkeypatch.setattr(pygame.key, "get_pressed", lambda: pressed)
    controller = Controller()
    for _ in range(300):
        controller.process_input(1 / 60)
        assert not controller.footstep
