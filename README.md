# Snake with autopilot

This Snake game was written in Python as part of a Final Project for the CST (PROG1784) program at Conestoga College. The goal is to eat as much food as possible without hitting a wall or your own body. You can **play it yourself** or *watch the autopilot play*.
The best five scores are saved.

## How to run

You need:

- Python 3.10 or newer
- Tkinter, which comes with most Python installs

No other packages are needed. From the project folder, run:

```text
python snake_game.py
```

To get the same food positions every time, run:

```text
python snake_game.py --seed 7
```

Use your computer's Python 3 command: `python`, `python3` or `py`.

## How to play

The game starts paused.

1. Press `P` to start or pause.
2. Steer with the arrow keys or `W`, `A`, `S`, `D`.
3. Eat the red food to grow and score a point.
4. After a game ends, press `R` to play again.

Other keys:

- `T` turns the autopilot on or off.
- `N` moves once while paused.

Autopilot games are not added to the score table.
