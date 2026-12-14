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

## Project files

- `snake_game.py`: game rules, window and controls
- `pathfinding.py`: autopilot, using breadth-first search
- `scores.py`: top-five score table, saved in `scores.json`

## Manual checks

### Check 1: autopilot reaches the first food

- Input: run `python snake_game.py`, press `T`, then press `N` until the score changes
- Expected response: the autopilot eats food without crashing, and the snake is always 3 squares longer than the score
- Actual response: at a score of `5`, the snake was 8 squares long and still running

![Autopilot game with a score of 5 and a snake 8 squares long](screenshots/test1.png)

### Check 2: a new score goes into the top-five table in order

- Input: play a manual game (autopilot off) until the game ends
- Expected response: if the score makes the top five, the game shows its rank, lists it in order from highest to lowest and keeps no more than five scores
- Actual response: the game ended with a score of `22`, showed `New high score: number 3` and listed `33, 24, 22, 19, 19`

![Game over screen showing a score of 22 ranked third in the top five](screenshots/test2.png)

## Known problems

- Late in a game, the autopilot can circle without reaching the food.

## Tools and references
- **AI help:** Claude (Anthropic) Helped me identify where there were bugs in the code preventing it from running, so that they could be addressed. 
- [Python tutorial: Classes](https://docs.python.org/3/tutorial/classes.html), for the `Game` and `App` classes
- [Python library: tkinter](https://docs.python.org/3/library/tkinter.html), for the game window and keyboard controls
- [Python library: argparse](https://docs.python.org/3/library/argparse.html), for the `--seed` option