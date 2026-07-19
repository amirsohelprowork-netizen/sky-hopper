"""Pipe obstacle implementation."""
from __future__ import annotations
import random
import pygame
from settings import SETTINGS


class PipePair:
    """A randomly positioned pipe pair."""
    def __init__(self, x: float, gap: int) -> None:
        self.x, self.gap, self.scored = x, gap, False
        low = SETTINGS.pipe_margin + gap // 2
        high = SETTINGS.height - SETTINGS.floor_height - SETTINGS.pipe_margin - gap // 2
        self.gap_y = random.randint(low, max(low, high))

    @property
    def top_rect(self) -> pygame.Rect:
        return pygame.Rect(int(self.x), 0, SETTINGS.pipe_width, self.gap_y - self.gap // 2)

    @property
    def bottom_rect(self) -> pygame.Rect:
        top = self.gap_y + self.gap // 2
        return pygame.Rect(int(self.x), top, SETTINGS.pipe_width, SETTINGS.height - SETTINGS.floor_height - top)

    def update(self, dt: float, speed: float) -> None:
        self.x -= speed * dt

    def collides(self, bird: pygame.Rect) -> bool:
        return bird.colliderect(self.top_rect) or bird.colliderect(self.bottom_rect)

    def draw(self, target: pygame.Surface) -> None:
        """Draw styled top and bottom pipes."""
        for rect, top_pipe in ((self.top_rect, True), (self.bottom_rect, False)):
            pygame.draw.rect(target, (31, 137, 70), rect)
            pygame.draw.rect(target, (83, 190, 87), (rect.x + 7, rect.y, 10, rect.height))
            cap_y = rect.bottom - 19 if top_pipe else rect.y
            cap = pygame.Rect(rect.x - 5, cap_y, rect.width + 10, 19)
            pygame.draw.rect(target, (26, 111, 55), cap, border_radius=3)
            pygame.draw.rect(target, (89, 203, 91), (cap.x + 7, cap.y + 3, 10, 13), border_radius=2)
