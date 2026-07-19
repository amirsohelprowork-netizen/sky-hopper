"""Screen UI and menus."""
from __future__ import annotations
import pygame


class UI:
    """Render text, menus, and overlays."""
    def __init__(self) -> None:
        self.title_font = pygame.font.Font(None, 66)
        self.large_font = pygame.font.Font(None, 48)
        self.font = pygame.font.Font(None, 30)
        self.small_font = pygame.font.Font(None, 22)

    def text(self, target: pygame.Surface, value: str, font: pygame.font.Font, color: tuple[int, int, int], center: tuple[int, int], shadow: bool = False) -> None:
        """Draw centered text with an optional shadow."""
        label = font.render(value, True, color)
        rect = label.get_rect(center=center)
        if shadow:
            target.blit(font.render(value, True, (51, 73, 87)), rect.move(2, 3))
        target.blit(label, rect)

    def menu(self, target: pygame.Surface, high_score: int) -> None:
        self.text(target, "SKY HOPPER", self.title_font, (255, 255, 255), (240, 135), True)
        self.text(target, "A tiny flight, a big challenge", self.small_font, (236, 249, 255), (240, 174))
        self.text(target, "PRESS SPACE OR CLICK", self.font, (255, 255, 255), (240, 565), True)
        self.text(target, f"Best: {high_score}", self.small_font, (255, 255, 255), (240, 600), True)

    def score(self, target: pygame.Surface, score: int) -> None:
        self.text(target, str(score), self.title_font, (255, 255, 255), (240, 72), True)

    def paused(self, target: pygame.Surface) -> None:
        self._veil(target)
        self.text(target, "PAUSED", self.large_font, (255, 255, 255), (240, 310), True)
        self.text(target, "Press P or Esc to continue", self.font, (255, 255, 255), (240, 352), True)

    def game_over(self, target: pygame.Surface, score: int, high_score: int) -> None:
        self._veil(target)
        panel = pygame.Rect(92, 235, 296, 214)
        pygame.draw.rect(target, (255, 248, 221), panel, border_radius=16)
        pygame.draw.rect(target, (202, 154, 79), panel, 3, border_radius=16)
        self.text(target, "GAME OVER", self.large_font, (68, 75, 86), (240, 274))
        self.text(target, f"Score   {score}", self.font, (68, 75, 86), (240, 328))
        self.text(target, f"Best     {high_score}", self.font, (68, 75, 86), (240, 362))
        self.text(target, "SPACE / CLICK TO RESTART", self.small_font, (68, 75, 86), (240, 416))

    @staticmethod
    def _veil(target: pygame.Surface) -> None:
        veil = pygame.Surface(target.get_size(), pygame.SRCALPHA)
        veil.fill((22, 43, 65, 116))
        target.blit(veil, (0, 0))
