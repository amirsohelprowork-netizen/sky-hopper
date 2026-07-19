# Sky Hopper

A polished Flappy Bird-inspired game for Python 3.12+ and pygame-ce. Its graphics, animated bird, particles, and sound effects are generated in code, so no external game assets are needed.

## Run

```powershell
cd FlappyBird
py -3.12 -m pip install -r requirements.txt
py -3.12 main.py
```

Use `python` instead of `py -3.12` if that is how Python 3.12+ is installed on your system.

## Controls

- Space, Up arrow, or left mouse button: flap, start, restart
- P or Escape: pause/resume
- Close the game window: quit

The best score is saved automatically to `highscores.json`. Difficulty increases as pipes speed up and their gaps narrow. Resize the game window freely; rendering preserves its design resolution.
