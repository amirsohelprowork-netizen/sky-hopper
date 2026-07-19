"""Particle effects."""
from __future__ import annotations
from dataclasses import dataclass
import random
import pygame


@dataclass
class Particle:
    position: pygame.Vector2
    velocity: pygame.Vector2
    color: tuple[int, int, int]
    life: float
    maximum_life: float
    radius: float

    def update(self, dt: float) -> bool:
        """Move and fade the particle."""
        self.position += self.velocity * dt
        self.velocity.y += 500 * dt
        self.life -= dt
        return self.life > 0

    def draw(self, target: pygame.Surface) -> None:
        """Draw a translucent dot."""
        radius = max(1, int(self.radius * self.life / self.maximum_life))
        layer = pygame.Surface((radius * 2 + 2, radius * 2 + 2), pygame.SRCALPHA)
        pygame.draw.circle(layer, (*self.color, int(255 * self.life / self.maximum_life)), (radius + 1, radius + 1), radius)
        target.blit(layer, (self.position.x - radius, self.position.y - radius))


class ParticleSystem:
    """Manage temporary visual effects."""
    def __init__(self) -> None:
        self.particles: list[Particle] = []

    def burst(self, x: float, y: float, count: int, color: tuple[int, int, int]) -> None:
        """Emit particles in a randomized upward fan."""
        for _ in range(count):
            lifetime = random.uniform(0.28, 0.65)
            velocity = pygame.Vector2(random.uniform(55, 190), 0).rotate(random.uniform(-160, -20))
            self.particles.append(Particle(pygame.Vector2(x, y), velocity, color, lifetime, lifetime, random.uniform(2, 5)))

    def update(self, dt: float) -> None:
        self.particles = [particle for particle in self.particles if particle.update(dt)]

    def draw(self, target: pygame.Surface) -> None:
        for particle in self.particles:
            particle.draw(target)
