"""Central configuration."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    width: int = 480
    height: int = 720
    fps: int = 60
    floor_height: int = 112
    bird_x: float = 130.0
    bird_size: int = 34
    gravity: float = 1180.0
    flap_velocity: float = -390.0
    pipe_width: int = 72
    pipe_gap: int = 176
    pipe_speed: float = 185.0
    pipe_interval: float = 1.38
    pipe_margin: int = 105
    title: str = "Sky Hopper"


SETTINGS = Settings()
