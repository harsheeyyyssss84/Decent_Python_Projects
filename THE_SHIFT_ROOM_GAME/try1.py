import tkinter as tk
from tkinter import font

# SHIFT//ROOM — a small, self-contained puzzle game.
# Every legal move rotates the room row you enter one tile in that direction.

GRID = [
    ["start", "plain", "wall", "plain", "plain"],
    ["plain", "wall", "plain", "plain", "wall"],
    ["plain", "plain", "plain", "wall", "plain"],
    ["wall", "plain", "wall", "plain", "plain"],
    ["plain", "plain", "plain", "plain", "exit"],
]
SIZE = len(GRID)
CELL = 82
GAP = 7
BG = "#0c1018"
PANEL = "#141c29"
TEXT = "#e7edf7"
MUTED = "#8b9ab1"
ACCENT = "#69f0c1"

class ShiftRoom:
    def __init__(self, root):
        self.root = root
        root.title("SHIFT//ROOM")
        root.configure(bg=BG)
        root.resizable(False, False)
        self.rooms = [row[:] for row in GRID]
        self.player = [0, 0]
        self.moves = 0
        self.won = False
        self.draw_ui()
        self.draw_board()
        root.bind("<Up>", lambda _e: self.move(-1, 0))
        root.bind("<Down>", lambda _e: self.move(1, 0))
        root.bind("<Left>", lambda _e: self.move(0, -1))
        root.bind("<Right>", lambda _e: self.move(0, 1))
        root.bind("<w>", lambda _e: self.move(-1, 0))
        root.bind("<s>", lambda _e: self.move(1, 0))
        root.bind("<a>", lambda _e: self.move(0, -1))
        root.bind("<d>", lambda _e: self.move(0, 1))
        root.bind("<r>", lambda _e: self.reset())

    def draw_ui(self):
        wrap = tk.Frame(self.root, bg=BG, padx=24, pady=20)
        wrap.pack()
        tk.Label(wrap, text="SHIFT//ROOM", bg=BG, fg=TEXT,
                 font=("Consolas", 24, "bold")).pack(anchor="w")
        tk.Label(wrap, text="THE MAP MOVES WHEN YOU DO", bg=BG, fg=ACCENT,
                 font=("Consolas", 10, "bold")).pack(anchor="w", pady=(2, 12))
        self.board = tk.Canvas(wrap, width=5*(CELL+GAP)+GAP,
                               height=5*(CELL+GAP)+GAP,
                               bg=BG, highlightthickness=0)
        self.board.pack()
        info = tk.Frame(wrap, bg=PANEL, padx=13, pady=10)
        info.pack(fill="x", pady=(12, 0))
        self.status = tk.Label(info, text="", bg=PANEL, fg=TEXT,
                               font=("Consolas", 10), justify="left", anchor="w")
        self.status.pack(fill="x")
        controls = tk.Frame(wrap, bg=BG)
        controls.pack(fill="x", pady=(12, 0))
        tk.Label(controls, text="MOVE  WASD / ARROWS     RESET  R",
                 bg=BG, fg=MUTED, font=("Consolas", 9)).pack(side="left")
        tk.Button(controls, text="RESTART", command=self.reset,
                  bg="#202c3d", fg=TEXT, activebackground="#2d3d53",
                  activeforeground=TEXT, relief="flat", padx=12, pady=5,
                  font=("Consolas", 9, "bold")).pack(side="right")

    def draw_board(self):
        self.board.delete("all")
        colors = {"plain": "#182333", "wall": "#30394a",
                  "start": "#173b3a", "exit": "#3b3159"}
        symbols = {"plain": "", "wall": "", "start": "IN",
                   "exit": "OUT"}
        for r in range(SIZE):
            for c in range(SIZE):
                x = GAP + c*(CELL+GAP)
                y = GAP + r*(CELL+GAP)
                kind = self.rooms[r][c]
                fill = colors[kind]
                outline = "#344257"
                if kind == "wall":
                    outline = "#5c6679"
                self.board.create_rectangle(x, y, x+CELL, y+CELL,
                    fill=fill, outline=outline, width=2)
                if kind == "wall":
                    self.board.create_line(x+19, y+19, x+CELL-19, y+CELL-19,
                        fill="#697589", width=4)
                    self.board.create_line(x+CELL-19, y+19, x+19, y+CELL-19,
                        fill="#697589", width=4)
                elif symbols[kind]:
                    self.board.create_text(x+CELL/2, y+16, text=symbols[kind],
                        fill=ACCENT if kind == "start" else "#d7b7ff",
                        font=("Consolas", 9, "bold"))
                if [r, c] == self.player:
                    self.board.create_oval(x+25, y+25, x+CELL-25, y+CELL-25,
                        fill=ACCENT, outline="#c5ffea", width=2)
                    self.board.create_oval(x+35, y+35, x+CELL-35, y+CELL-35,
                        fill="#0c1018", outline="")
        if self.won:
            message = f"EXIT FOUND in {self.moves} moves. Press R to play again."
        else:
            message = f"MOVES  {self.moves:02d}     ROWS / COLUMNS SHIFT AS YOU MOVE."
        self.status.config(text=message, fg=ACCENT if self.won else TEXT)

    def move(self, dr, dc):
        if self.won:
            return
        nr, nc = self.player[0] + dr, self.player[1] + dc
        if not (0 <= nr < SIZE and 0 <= nc < SIZE):
            return
        if self.rooms[nr][nc] == "wall":
            return
        self.player = [nr, nc]
        self.moves += 1
        row = self.rooms[nr]
        if dc == 1:
            row.insert(0, row.pop())
        elif dc == -1:
            row.append(row.pop(0))
        elif dr == 1:
            bottom = self.rooms[-1][nc]
            for rr in range(SIZE - 1, 0, -1):
                self.rooms[rr][nc] = self.rooms[rr - 1][nc]
            self.rooms[0][nc] = bottom
        elif dr == -1:
            top = self.rooms[0][nc]
            for rr in range(SIZE - 1):
                self.rooms[rr][nc] = self.rooms[rr + 1][nc]
            self.rooms[-1][nc] = top
        if self.rooms[nr][nc] == "exit":
            self.won = True
        self.draw_board()

    def reset(self):
        self.rooms = [row[:] for row in GRID]
        self.player = [0, 0]
        self.moves = 0
        self.won = False
        self.draw_board()

if __name__ == "__main__":
    window = tk.Tk()
    ShiftRoom(window)
    window.mainloop()