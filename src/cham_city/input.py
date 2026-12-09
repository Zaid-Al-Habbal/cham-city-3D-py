"""Keyboard and mouse state to camera commands."""

from __future__ import annotations

import pygame

from .camera import Camera


class Input:
    def __init__(self, camera: Camera):
        self.camera = camera
        self.mouse_captured = False

    def capture_mouse(self, captured: bool) -> None:
        self.mouse_captured = captured
        pygame.mouse.set_visible(not captured)
        pygame.event.set_grab(captured)
        pygame.mouse.get_rel()  # discard the jump from the previous position

    def handle_event(self, event: pygame.event.Event) -> bool:
        """Return False when the app should quit."""
        if event.type == pygame.QUIT:
            return False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                if self.mouse_captured:
                    self.capture_mouse(False)
                else:
                    return False
            elif event.key == pygame.K_f:
                self.camera.fly = not self.camera.fly
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and not self.mouse_captured:
            self.capture_mouse(True)
        elif event.type == pygame.MOUSEWHEEL:
            self.camera.scroll(event.y)
        return True

    def update(self, dt: float) -> None:
        keys = pygame.key.get_pressed()
        self.camera.running = keys[pygame.K_LSHIFT] or keys[pygame.K_RSHIFT]
        forward = (keys[pygame.K_w] or keys[pygame.K_UP]) - (keys[pygame.K_s] or keys[pygame.K_DOWN])
        strafe = (keys[pygame.K_d] or keys[pygame.K_RIGHT]) - (keys[pygame.K_a] or keys[pygame.K_LEFT])
        if forward or strafe:
            self.camera.move(float(forward), float(strafe), dt)
        if self.mouse_captured:
            dx, dy = pygame.mouse.get_rel()
            self.camera.look(dx, -dy)
