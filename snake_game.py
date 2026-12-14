import argparse
from html import parser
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
    def __init__(self, root, seed=None, score_file=SCORE_FILE):
        self.root = root
        self.seed = seed
        self.score_file = score_file
        self.table = scores.load_scores(score_file)
        self.job = None
        self.label = tk.Label(root, font=("Arial", 14))
        self.label.pack(pady=4)
        self.canvas = tk.Canvas(root, width=COLS * CELL, height=ROWS * CELL, bg="#496F96", highlightthickness=0)
        self.canvas.pack()
        bottom = tk.Frame(root, bg="#263238")
        bottom.pack(fill="x")
        tk.Label(bottom, text="P start/pause   N one move   T autopilot   R restart", bg="#263238", fg="white").pack(pady=(6, 0))
        tk.Label(bottom, text=COPYRIGHT, font=("Arial", 9), bg="#263238", fg="#b0bec5").pack(pady=(0, 6))
        root.bind("<Key>", self.key)
        self.restart()

    def restart(self):
        if self.job:
            self.root.after_cancel(self.job)
        self.game = Game(self.seed)
        self.paused = True
        self.auto = False
        self.used_auto = False
        self.recorded = False
        self.rank = None
        self.draw()
        self.tick()
 
    def key(self, event):
        name = event.keysym if len(event.keysym) > 1 else event.keysym.lower()
        if name == "r":
            self.restart()
            return
        if self.game.over:
            return
        if name == "p":
            self.paused = not self.paused
        elif name == "t":
            self.auto = not self.auto
            self.game.turns = []
        elif name == "n" and self.paused:
            self.advance()
        elif name in DIRS and not self.auto:
            self.game.turn(DIRS[name])
        self.draw()

    def advance(self):
        if self.auto:
            self.used_auto = True
            move = pathfinding.next_move(self.game.snake, self.game.food, COLS, ROWS)
            if move:
                self.game.turns = [move]
        self.game.step()
        if self.game.over and not self.recorded:
            self.record()
    
    def record(self):
        self.recorded = True
        if self.used_auto:
            return
        self.table, self.rank = scores.add_score(
            self.table, self.game.score, date.today().isoformat())
        if self.rank:
            try:
                scores.save_scores(self.score_file, self.table)
            except OSError as error:
                print("Could not save scores:", error)

    def tick(self):
        if not self.paused and not self.game.over:
            self.advance()
            self.draw()
        delay = max(60, 140 - 4 * self.game.score)
        self.job = self.root.after(delay, self.tick)
    
 
    def square(self, pos, color):
        x, y = pos[0] * CELL, pos[1] * CELL
        self.canvas.create_rectangle(x + 1, y + 1, x + CELL - 1, y + CELL - 1, fill=color, width=0)

    def message(self):
        if self.game.over:
            lines = ["You win!" if self.game.food is None else "Game over"]
            if self.used_auto:
                lines.append("Autopilot games are not ranked")
            elif self.rank:
                lines.append(f"New high score: number {self.rank}")
            lines.append("")
            lines += [f"{i}.  {e['score']}   {e['date']}" for i, e in enumerate(self.table, 1)]
            lines += ["", "Press R to play again"]
            return "\n".join(lines)
        if self.paused:
            return "Paused. Press P to start"
        return None
    
    def draw(self):
        g = self.game
        best = self.table[0]["score"] if self.table else 0
        mode = "Autopilot" if self.auto else "Manual"
        self.label.config(text=f"Score: {g.score}    Best: {best}    {mode}")
        self.canvas.delete("all")
        if g.food:
            self.square(g.food, "#ff5252")
        for i, part in enumerate(g.snake):
            self.square(part, "#a5f06b" if i == 0 else "#4caf50")
        message = self.message()
        if message:
            y = ROWS * CELL / 2 if g.over else CELL * 2
            self.canvas.create_text(COLS * CELL / 2, y, text=message, fill="white", font=("Arial", 18, "bold"), justify="center")
 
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