"""Generated audio effects with an audio-device-safe fallback."""
from __future__ import annotations
from array import array
import math
import pygame


class SoundManager:
    """Create all sound effects in code."""
    def __init__(self) -> None:
        self.sounds: dict[str, pygame.mixer.Sound] = {}
        if pygame.mixer.get_init():
            self.sounds = {"flap": self._tone(620, .07, .27), "score": self._tone(900, .12, .22), "hit": self._tone(120, .20, .30)}

    @staticmethod
    def _tone(frequency: float, seconds: float, volume: float) -> pygame.mixer.Sound:
        rate, count = 44100, int(44100 * seconds)
        samples = array("h")
        for index in range(count):
            wave = math.sin(2 * math.pi * frequency * index / rate)
            samples.extend((int(32767 * volume * (1 - index / count) * wave),) * 2)
        return pygame.mixer.Sound(buffer=samples)

    def play(self, name: str) -> None:
        """Play a named effect when sound is enabled."""
        if sound := self.sounds.get(name):
            sound.play()
