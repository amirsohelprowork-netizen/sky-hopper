"""Player bird physics and rendering."""
from __future__ import annotations
import math
import pygame
from settings import SETTINGS
from utils import clamp


class Bird:
    """The animated player avatar."""
    def __init__(self) -> None:
        self.position = pygame.Vector2(SETTINGS.bird_x, SETTINGS.height * 0.46)
        self.velocity_y = 0.0
        self.time = 0.0
        self.rotation = 0.0

    @property
    def rect(self) -> pygame.Rect:
        """A forgiving collision rectangle."""
        size = SETTINGS.bird_size - 8
        return pygame.Rect(int(self.position.x - size / 2), int(self.position.y - size / 2), size, size)

    def reset(self) -> None:
        self.position.update(SETTINGS.bird_x, SETTINGS.height * 0.46)
        self.velocity_y = self.time = self.rotation = 0.0

    def flap(self) -> None:
        self.velocity_y = SETTINGS.flap_velocity

    def update(self, dt: float, playing: bool) -> None:
        self.time += dt
        if playing:
            self.velocity_y += SETTINGS.gravity * dt
            self.position.y += self.velocity_y * dt
            self.rotation = clamp(-self.velocity_y * 0.11, -30, 85)
        else:
            self.position.y = SETTINGS.height * 0.46 + math.sin(self.time * 3.4) * 7
            self.rotation = math.sin(self.time * 3.4) * 5

    def draw(self, target: pygame.Surface) -> None:
        """Draw an asset-free cartoon bird."""
        size = SETTINGS.bird_size
        image = pygame.Surface((size + 12, size + 12), pygame.SRCALPHA)
        center = (size + 12) // 2
        pygame.draw.ellipse(image, (178, 108, 23), (6, 11, size - 1, size - 5))
        pygame.draw.ellipse(image, (255, 213, 58), (7, 7, size - 4, size - 4))
        pygame.draw.ellipse(image, (255, 236, 104), (10, center + int(math.sin(self.time * 14) * 3), size // 2, size // 2))
        pygame.draw.circle(image, (255, 255, 255), (center + 8, center - 7), 7)
        pygame.draw.circle(image, (38, 49, 63), (center + 10, center - 6), 3)
        pygame.draw.polygon(image, (245, 111, 34), [(size + 3, center), (size + 11, center + 4), (size + 3, center + 7)])
        image = pygame.transform.rotozoom(image, self.rotation, 1.0)
        target.blit(image, image.get_rect(center=self.position))
