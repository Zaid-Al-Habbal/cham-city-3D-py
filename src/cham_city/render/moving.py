"""Moving parts: mall door, escalators, elevator and car (milestone 5).

These are the hooks ``Renderer::render()`` calls. They do nothing yet, so the scene renders in its
initial pose (door shut, escalator belts at rest, elevator at the ground floor).
"""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from ..controller import Controller
    from .renderer import Renderer


class MovingParts:
    def __init__(self, renderer: Renderer):
        self.r = renderer

    def handle_elevator(self, c: Controller, cam_y: float) -> None: ...

    def tick_escalator(self) -> None: ...

    def turn_esc_on(self) -> None: ...

    def turn_esc2_on(self) -> None: ...

    def escalator_down(self, c: Controller, x: float, y: float, z: float) -> None: ...

    def escalator_up(self, c: Controller, x: float, y: float, z: float) -> None: ...

    def mall_door(self, x: float, y: float, z: float) -> None: ...
