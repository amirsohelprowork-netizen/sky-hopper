"""Game simulation and rendering orchestration."""
from __future__ import annotations
from enum import Enum, auto
from pathlib import Path
import random
import pygame
from bird import Bird
from particles import ParticleSystem
from pipe import PipePair
from settings import SETTINGS
from sound import SoundManager
from ui import UI
from utils import load_high_score, save_high_score


class GameState(Enum):
    """The possible interactive game states."""
    MENU = auto()
    PLAYING = auto()
    PAUSED = auto()
    GAME_OVER = auto()


class Game:
    """Own the session, game loop, state transitions, and drawing."""
    def __init__(self) -> None:
        pygame.init()
        try:
            pygame.mixer.init(frequency=44100, size=-16, channels=2)
        except pygame.error:
            pass
        self.window = pygame.display.set_mode((SETTINGS.width, SETTINGS.height), pygame.RESIZABLE)
        pygame.display.set_caption(SETTINGS.title)
        self.canvas = pygame.Surface((SETTINGS.width, SETTINGS.height)).convert()
        self.clock, self.ui, self.sound = pygame.time.Clock(), UI(), SoundManager()
        self.bird, self.particles, self.pipes = Bird(), ParticleSystem(), []
        self.state, self.score, self.spawn_timer = GameState.MENU, 0, 0.0
        self.background_offset, self.shake_time, self.running = 0.0, 0.0, True
        self.high_score_path = Path(__file__).with_name("highscores.json")
        self.high_score = load_high_score(self.high_score_path)

    def run(self) -> None:
        """Run the game until the window is closed."""
        while self.running:
            dt = min(self.clock.tick(SETTINGS.fps) / 1000.0, 0.05)
            self._events()
            self._update(dt)
            self._draw()
        pygame.quit()

    def _events(self) -> None:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_SPACE, pygame.K_UP):
                    self._action()
                elif event.key in (pygame.K_p, pygame.K_ESCAPE):
                    if self.state == GameState.PLAYING:
                        self.state = GameState.PAUSED
                    elif self.state == GameState.PAUSED:
                        self.state = GameState.PLAYING
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                self._action()

    def _action(self) -> None:
        if self.state in (GameState.MENU, GameState.GAME_OVER):
            self._start_game()
        elif self.state == GameState.PLAYING:
            self.bird.flap()
            self.particles.burst(self.bird.position.x - 14, self.bird.position.y + 8, 7, (255, 242, 174))
            self.sound.play("flap")

    def _start_game(self) -> None:
        self.state, self.score, self.spawn_timer = GameState.PLAYING, 0, .8
        self.pipes.clear()
        self.particles.particles.clear()
        self.bird.reset()
        self.bird.flap()
        self.sound.play("flap")

    def _update(self, dt: float) -> None:
        self.background_offset = (self.background_offset + 32 * dt) % SETTINGS.width
        self.particles.update(dt)
        if self.state == GameState.MENU:
            self.bird.update(dt, False)
            return
        if self.state != GameState.PLAYING:
            return
        self.bird.update(dt, True)
        speed, gap = SETTINGS.pipe_speed + min(self.score * 4.5, 105), max(116, SETTINGS.pipe_gap - self.score * 2)
        self.spawn_timer -= dt
        if self.spawn_timer <= 0:
            self.pipes.append(PipePair(SETTINGS.width + 20, gap))
            self.spawn_timer += max(.93, SETTINGS.pipe_interval - self.score * .012)
        for pipe in self.pipes:
            pipe.update(dt, speed)
            if not pipe.scored and pipe.x + SETTINGS.pipe_width < self.bird.position.x:
                pipe.scored = True
                self.score += 1
                self.sound.play("score")
                self.particles.burst(self.bird.position.x, self.bird.position.y, 12, (255, 255, 255))
        self.pipes = [pipe for pipe in self.pipes if pipe.x + SETTINGS.pipe_width > -8]
        floor_hit = self.bird.rect.bottom >= SETTINGS.height - SETTINGS.floor_height
        ceiling_hit = self.bird.rect.top <= 0
        if floor_hit or ceiling_hit or any(pipe.collides(self.bird.rect) for pipe in self.pipes):
            self._end_game()
        self.shake_time = max(0.0, self.shake_time - dt)

    def _end_game(self) -> None:
        if self.state != GameState.PLAYING:
            return
        self.state, self.shake_time = GameState.GAME_OVER, .22
        self.sound.play("hit")
        self.particles.burst(self.bird.position.x, self.bird.position.y, 28, (255, 211, 61))
        if self.score > self.high_score:
            self.high_score = self.score
            save_high_score(self.high_score_path, self.high_score)

    def _background(self) -> None:
        self.canvas.fill((93, 190, 232))
        for x in range(-60, SETTINGS.width + 100, 118):
            cloud_x = x - self.background_offset * .25
            y = 172 + int(((x + self.background_offset) % 170) * .20)
            pygame.draw.ellipse(self.canvas, (170, 225, 243), (cloud_x, y, 112, 27))
            pygame.draw.ellipse(self.canvas, (199, 237, 248), (cloud_x + 28, y - 13, 57, 29))

    def _draw(self) -> None:
        self._background()
        for pipe in self.pipes:
            pipe.draw(self.canvas)
        self.particles.draw(self.canvas)
        self.bird.draw(self.canvas)
        floor_y = SETTINGS.height - SETTINGS.floor_height
        pygame.draw.rect(self.canvas, (109, 187, 70), (0, floor_y, SETTINGS.width, 18))
        pygame.draw.rect(self.canvas, (229, 210, 111), (0, floor_y + 18, SETTINGS.width, SETTINGS.floor_height))
        for x in range(-20, SETTINGS.width + 30, 28):
            pygame.draw.line(self.canvas, (202, 180, 80), (x, floor_y + 29), (x + 15, floor_y + 44), 2)
        if self.state == GameState.MENU:
            self.ui.menu(self.canvas, self.high_score)
        elif self.state in (GameState.PLAYING, GameState.PAUSED):
            self.ui.score(self.canvas, self.score)
            if self.state == GameState.PAUSED:
                self.ui.paused(self.canvas)
        else:
            self.ui.game_over(self.canvas, self.score, self.high_score)
        offset = (random.uniform(-5, 5), random.uniform(-5, 5)) if self.shake_time > 0 else (0, 0)
        self.window.fill((0, 0, 0))
        self.window.blit(pygame.transform.smoothscale(self.canvas, self.window.get_size()), offset)
        pygame.display.flip()
