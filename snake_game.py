import argparse
import random
import tkinter as tk
from datetime import date
from pathlib import Path

import pathfinding
import scores
 
COLS, ROWS, CELL = 24, 20, 24
COPYRIGHT = "\u00a9 2026 Juan David Barrios Rozo"
SCORE_FILE = Path(__file__).with_name("scores.json")
DIRS = {"Up": (0, -1), "Down": (0, 1), "Left": (-1, 0), "Right": (1, 0),
        "w": (0, -1), "s": (0, 1), "a": (-1, 0), "d": (1, 0)}
 
 
class Game:
    def __init__(self, seed=None):
        self.random = random.Random(seed)
        x, y = COLS // 2, ROWS // 2
        self.snake = [(x, y), (x - 1, y), (x - 2, y)] #head first
        self.direction = (1, 0)
        self.turns = []
        self.score = 0
        self.over = False
        self.place_food()

    def place_food(self):
        free = [(x, y) for x in range(COLS) for y in range(ROWS) if (x, y) not in self.snake]
        self.food = self.random.choice(free) if free else None

    def turn(self, new):
        last = self.turns[-1] if self.turns else self.direction
        if len(self.turns) < 2 and new != last and new != (-last[0], -last[1]):
            self.turns.append(new)

    def step(self):
        if self.over:
            return
        if self.turns:
            self.direction = self.turns.pop(0)
        x, y = self.snake[0]
        head = (x + self.direction[0], y + self.direction[1])
        eating = head == self.food
        body = self.snake if eating else self.snake[:-1]
        if not (0 <= head[0] < COLS and 0 <= head[1] < ROWS) or head in body:
            self.over = True
            return
        self.snake = [head] + body
        if eating:
            self.score += 1
            self.place_food()
            if self.food is None: 
                self.over = True

 
class App:
    def __init__(self, root):
        self.root = root
        self.best = 0
        self.table = scores.load_scores(score_file)
        self.job = None
        self.label = tk.Label(root, font=("Arial", 14))
        self.label.pack(pady=4)
        self.canvas = tk.Canvas(root, width=COLS * CELL, height=ROWS * CELL, bg="#496F96", highlightthickness=0)
        self.canvas.pack()
        root.bind("<Key>", self.key)
        self.restart()

    def restart(self):
        if self.job:
            self.root.after_cancel(self.job)
        self.game = Game()
        self.paused = False
        self.tick()
 
    def key(self, event):
        name = event.keysym if len(event.keysym) > 1 else event.keysym.lower()
        if name == "r":
            self.restart()
        elif name == "p" and not self.game.over:
            self.paused = not self.paused
            self.draw()
        elif name in DIRS and not self.paused:
            self.game.turn(DIRS[name])

    def tick(self):
        if not self.paused:
            self.game.step()
            self.best = max(self.best, self.game.score)
            self.draw()
        delay = max(60, 140 - 4 * self.game.score)
        self.job = self.root.after(delay, self.tick)
 
    def square(self, pos, color):
        x, y = pos[0] * CELL, pos[1] * CELL
        self.canvas.create_rectangle(x + 1, y + 1, x + CELL - 1, y + CELL - 1,
                                     fill=color, width=0)
 
    def draw(self):
        g = self.game
        self.label.config(text=f"Score: {g.score}    Best: {self.best}")
        self.canvas.delete("all")
        if g.food:
            self.square(g.food, "red")
        for i, part in enumerate(g.snake):
            self.square(part, "green" if i == 0 else "darkgreen")
        message = None
        if g.over:
            message = "You win!" if g.food is None else "Game over"
            message += "\nPress R to play again"
        elif self.paused:
            message = "Paused"
        if message:
            self.canvas.create_text(COLS * CELL / 2, ROWS * CELL / 2, text=message,
                                    fill="white", font=("Arial", 24, "bold"), justify="center")

    def main():
    parser = argparse.ArgumentParser(description="Snake with autopilot")
    parser.add_argument("--seed", type=int, help="repeat the same food positions")
    args = parser.parse_args()
    root = tk.Tk()
    root.title("Snake")
    root.resizable(False, False)
    App(root, args.seed)
    root.mainloop()

if __name__ == "__main__":
    main()