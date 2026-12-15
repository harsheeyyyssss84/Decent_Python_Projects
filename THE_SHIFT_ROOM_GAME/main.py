# # # # # # import tkinter as tk
# # # # # # from tkinter import font

# # # # # # # SHIFT//ROOM — a small, self-contained puzzle game.
# # # # # # # Every legal move rotates the room row you enter one tile in that direction.

# # # # # # GRID = [
# # # # # #     ["start", "plain", "wall", "plain", "plain"],
# # # # # #     ["plain", "wall", "plain", "plain", "wall"],
# # # # # #     ["plain", "plain", "plain", "wall", "plain"],
# # # # # #     ["wall", "plain", "wall", "plain", "plain"],
# # # # # #     ["plain", "plain", "plain", "plain", "exit"],
# # # # # # ]
# # # # # # SIZE = len(GRID)
# # # # # # CELL = 82
# # # # # # GAP = 7
# # # # # # BG = "#0c1018"
# # # # # # PANEL = "#141c29"
# # # # # # TEXT = "#e7edf7"
# # # # # # MUTED = "#8b9ab1"
# # # # # # ACCENT = "#69f0c1"

# # # # # # class ShiftRoom:
# # # # # #     def __init__(self, root):
# # # # # #         self.root = root
# # # # # #         root.title("SHIFT//ROOM")
# # # # # #         root.configure(bg=BG)
# # # # # #         root.resizable(False, False)
# # # # # #         self.rooms = [row[:] for row in GRID]
# # # # # #         self.player = [0, 0]
# # # # # #         self.moves = 0
# # # # # #         self.won = False
# # # # # #         self.draw_ui()
# # # # # #         self.draw_board()
# # # # # #         root.bind("<Up>", lambda _e: self.move(-1, 0))
# # # # # #         root.bind("<Down>", lambda _e: self.move(1, 0))
# # # # # #         root.bind("<Left>", lambda _e: self.move(0, -1))
# # # # # #         root.bind("<Right>", lambda _e: self.move(0, 1))
# # # # # #         root.bind("<w>", lambda _e: self.move(-1, 0))
# # # # # #         root.bind("<s>", lambda _e: self.move(1, 0))
# # # # # #         root.bind("<a>", lambda _e: self.move(0, -1))
# # # # # #         root.bind("<d>", lambda _e: self.move(0, 1))
# # # # # #         root.bind("<r>", lambda _e: self.reset())

# # # # # #     def draw_ui(self):
# # # # # #         wrap = tk.Frame(self.root, bg=BG, padx=24, pady=20)
# # # # # #         wrap.pack()
# # # # # #         tk.Label(wrap, text="SHIFT//ROOM", bg=BG, fg=TEXT,
# # # # # #                  font=("Consolas", 24, "bold")).pack(anchor="w")
# # # # # #         tk.Label(wrap, text="THE MAP MOVES WHEN YOU DO", bg=BG, fg=ACCENT,
# # # # # #                  font=("Consolas", 10, "bold")).pack(anchor="w", pady=(2, 12))
# # # # # #         self.board = tk.Canvas(wrap, width=5*(CELL+GAP)+GAP,
# # # # # #                                height=5*(CELL+GAP)+GAP,
# # # # # #                                bg=BG, highlightthickness=0)
# # # # # #         self.board.pack()
# # # # # #         info = tk.Frame(wrap, bg=PANEL, padx=13, pady=10)
# # # # # #         info.pack(fill="x", pady=(12, 0))
# # # # # #         self.status = tk.Label(info, text="", bg=PANEL, fg=TEXT,
# # # # # #                                font=("Consolas", 10), justify="left", anchor="w")
# # # # # #         self.status.pack(fill="x")
# # # # # #         controls = tk.Frame(wrap, bg=BG)
# # # # # #         controls.pack(fill="x", pady=(12, 0))
# # # # # #         tk.Label(controls, text="MOVE  WASD / ARROWS     RESET  R",
# # # # # #                  bg=BG, fg=MUTED, font=("Consolas", 9)).pack(side="left")
# # # # # #         tk.Button(controls, text="RESTART", command=self.reset,
# # # # # #                   bg="#202c3d", fg=TEXT, activebackground="#2d3d53",
# # # # # #                   activeforeground=TEXT, relief="flat", padx=12, pady=5,
# # # # # #                   font=("Consolas", 9, "bold")).pack(side="right")

# # # # # #     def draw_board(self):
# # # # # #         self.board.delete("all")
# # # # # #         colors = {"plain": "#182333", "wall": "#30394a",
# # # # # #                   "start": "#173b3a", "exit": "#3b3159"}
# # # # # #         symbols = {"plain": "", "wall": "", "start": "IN",
# # # # # #                    "exit": "OUT"}
# # # # # #         for r in range(SIZE):
# # # # # #             for c in range(SIZE):
# # # # # #                 x = GAP + c*(CELL+GAP)
# # # # # #                 y = GAP + r*(CELL+GAP)
# # # # # #                 kind = self.rooms[r][c]
# # # # # #                 fill = colors[kind]
# # # # # #                 outline = "#344257"
# # # # # #                 if kind == "wall":
# # # # # #                     outline = "#5c6679"
# # # # # #                 self.board.create_rectangle(x, y, x+CELL, y+CELL,
# # # # # #                     fill=fill, outline=outline, width=2)
# # # # # #                 if kind == "wall":
# # # # # #                     self.board.create_line(x+19, y+19, x+CELL-19, y+CELL-19,
# # # # # #                         fill="#697589", width=4)
# # # # # #                     self.board.create_line(x+CELL-19, y+19, x+19, y+CELL-19,
# # # # # #                         fill="#697589", width=4)
# # # # # #                 elif symbols[kind]:
# # # # # #                     self.board.create_text(x+CELL/2, y+16, text=symbols[kind],
# # # # # #                         fill=ACCENT if kind == "start" else "#d7b7ff",
# # # # # #                         font=("Consolas", 9, "bold"))
# # # # # #                 if [r, c] == self.player:
# # # # # #                     self.board.create_oval(x+25, y+25, x+CELL-25, y+CELL-25,
# # # # # #                         fill=ACCENT, outline="#c5ffea", width=2)
# # # # # #                     self.board.create_oval(x+35, y+35, x+CELL-35, y+CELL-35,
# # # # # #                         fill="#0c1018", outline="")
# # # # # #         if self.won:
# # # # # #             message = f"EXIT FOUND in {self.moves} moves. Press R to play again."
# # # # # #         else:
# # # # # #             message = f"MOVES  {self.moves:02d}     ROWS / COLUMNS SHIFT AS YOU MOVE."
# # # # # #         self.status.config(text=message, fg=ACCENT if self.won else TEXT)

# # # # # #     def move(self, dr, dc):
# # # # # #         if self.won:
# # # # # #             return
# # # # # #         nr, nc = self.player[0] + dr, self.player[1] + dc
# # # # # #         if not (0 <= nr < SIZE and 0 <= nc < SIZE):
# # # # # #             return
# # # # # #         if self.rooms[nr][nc] == "wall":
# # # # # #             return
# # # # # #         self.player = [nr, nc]
# # # # # #         self.moves += 1
# # # # # #         row = self.rooms[nr]
# # # # # #         if dc == 1:
# # # # # #             row.insert(0, row.pop())
# # # # # #         elif dc == -1:
# # # # # #             row.append(row.pop(0))
# # # # # #         elif dr == 1:
# # # # # #             bottom = self.rooms[-1][nc]
# # # # # #             for rr in range(SIZE - 1, 0, -1):
# # # # # #                 self.rooms[rr][nc] = self.rooms[rr - 1][nc]
# # # # # #             self.rooms[0][nc] = bottom
# # # # # #         elif dr == -1:
# # # # # #             top = self.rooms[0][nc]
# # # # # #             for rr in range(SIZE - 1):
# # # # # #                 self.rooms[rr][nc] = self.rooms[rr + 1][nc]
# # # # # #             self.rooms[-1][nc] = top
# # # # # #         if self.rooms[nr][nc] == "exit":
# # # # # #             self.won = True
# # # # # #         self.draw_board()

# # # # # #     def reset(self):
# # # # # #         self.rooms = [row[:] for row in GRID]
# # # # # #         self.player = [0, 0]
# # # # # #         self.moves = 0
# # # # # #         self.won = False
# # # # # #         self.draw_board()

# # # # # # if __name__ == "__main__":
# # # # # #     window = tk.Tk()
# # # # # #     ShiftRoom(window)
# # # # # #     window.mainloop()

# # # # # # -------------------------------------------------------------------------------------------

# # # # # import math
# # # # # import tkinter as tk

# # # # # # SHIFT//ROOM — neon corridor puzzler, built with Python's standard library.

# # # # # LEVELS = [
# # # # #     {
# # # # #         "name": "BOOT SEQUENCE", "hint": "Two right steps. Watch the exit slide toward you.",
# # # # #         "map": ["....."] * 5, "start": (2, 0), "exit": (2, 4), "par": 2,
# # # # #     },
# # # # #     {
# # # # #         "name": "SPLIT DECISION", "hint": "Walls split corridors. Turn around the middle block.",
# # # # #         "map": ["#....", "..#.#", ".....", "#.#..", ".#..."],
# # # # #         "start": (2, 4), "exit": (2, 1), "par": 4,
# # # # #     },
# # # # #     {
# # # # #         "name": "CROSS CURRENT", "hint": "Use the vertical lane to pull the exit into reach.",
# # # # #         "map": [".#...", ".....", "#.#.#", "#.#..", "....."],
# # # # #         "start": (2, 3), "exit": (3, 4), "par": 7,
# # # # #     },
# # # # #     {
# # # # #         "name": "THE DETOUR", "hint": "A short corridor can sling the exit around a corner.",
# # # # #         "map": [".....", ".....", ".#.#.", "..#..", "...##"],
# # # # #         "start": (3, 1), "exit": (3, 4), "par": 8,
# # # # #     },
# # # # #     {
# # # # #         "name": "ECHO CHAMBER", "hint": "Plan two turns ahead. Every move shifts a whole lane.",
# # # # #         "map": [".....", ".....", "##...", "..#..", "....."],
# # # # #         "start": (2, 4), "exit": (3, 1), "par": 11,
# # # # #     },
# # # # #     {
# # # # #         "name": "NARROW SIGNAL", "hint": "Read the gaps. The exit can move through crossings.",
# # # # #         "map": ["#....", "#.#..", "..###", ".#...", "....."],
# # # # #         "start": (4, 2), "exit": (0, 4), "par": 13,
# # # # #     },
# # # # #     {
# # # # #         "name": "OFFSET ENGINE", "hint": "Several lanes interact. Watch where the portal will land.",
# # # # #         "map": ["...##", "..#..", ".#..#", "..#..", "#...."],
# # # # #         "start": (3, 3), "exit": (1, 1), "par": 14,
# # # # #     },
# # # # #     {
# # # # #         "name": "FINAL FLUX", "hint": "The whole board is in play. Think, shift, repeat.",
# # # # #         "map": ["#....", "..#..", ".#...", ".....", ".#..."],
# # # # #         "start": (3, 3), "exit": (1, 1), "par": 16,
# # # # #     },
# # # # # ]

# # # # # N = 5
# # # # # CELL = 92
# # # # # GAP = 9
# # # # # PAD = 18
# # # # # BOARD_SIZE = PAD * 2 + N * CELL + (N - 1) * GAP
# # # # # BG = "#090d16"
# # # # # PANEL = "#111a29"
# # # # # PANEL_2 = "#172337"
# # # # # TEXT = "#edf4ff"
# # # # # MUTED = "#91a1ba"
# # # # # TEAL = "#65f7d1"
# # # # # PINK = "#ff68c8"
# # # # # PURPLE = "#a58bff"
# # # # # BLUE = "#65b8ff"
# # # # # ROOM_COLORS = ["#173047", "#1b3540", "#252c49", "#203a36"]

# # # # # class ShiftRoom:
# # # # #     def __init__(self, root):
# # # # #         self.root = root
# # # # #         root.title("SHIFT//ROOM  |  A corridor-shifting puzzle")
# # # # #         root.configure(bg=BG)
# # # # #         root.resizable(False, False)
# # # # #         self.level_index = 0
# # # # #         self.unlocked = 0
# # # # #         self.completed = set()
# # # # #         self.busy = False
# # # # #         self.animation = None
# # # # #         self.player_motion = None
# # # # #         self.moves = 0
# # # # #         self.won = False
# # # # #         self.pulse = 0
# # # # #         self.message = "READY WHEN YOU ARE."
# # # # #         self.message_color = TEAL
# # # # #         self.load_level(0)
# # # # #         self.build_ui()
# # # # #         self.draw_board()
# # # # #         self.root.bind("<Up>", lambda _e: self.move(-1, 0))
# # # # #         self.root.bind("<Down>", lambda _e: self.move(1, 0))
# # # # #         self.root.bind("<Left>", lambda _e: self.move(0, -1))
# # # # #         self.root.bind("<Right>", lambda _e: self.move(0, 1))
# # # # #         self.root.bind("<w>", lambda _e: self.move(-1, 0))
# # # # #         self.root.bind("<s>", lambda _e: self.move(1, 0))
# # # # #         self.root.bind("<a>", lambda _e: self.move(0, -1))
# # # # #         self.root.bind("<d>", lambda _e: self.move(0, 1))
# # # # #         self.root.bind("<r>", lambda _e: self.reset_level())
# # # # #         self.root.bind("<Return>", lambda _e: self.next_level())
# # # # #         self.animate_idle()

# # # # #     def load_level(self, index):
# # # # #         self.level_index = index
# # # # #         spec = LEVELS[index]
# # # # #         self.floor = [list(row) for row in spec["map"]]
# # # # #         self.tiles = [[(r * 3 + c * 2 + index) % len(ROOM_COLORS)
# # # # #                        for c in range(N)] for r in range(N)]
# # # # #         self.player = spec["start"]
# # # # #         self.exit = spec["exit"]
# # # # #         self.moves = 0
# # # # #         self.won = False
# # # # #         self.busy = False
# # # # #         self.animation = None
# # # # #         self.player_motion = None
# # # # #         self.message = spec["hint"].upper()
# # # # #         self.message_color = TEAL

# # # # #     def build_ui(self):
# # # # #         outer = tk.Frame(self.root, bg=BG, padx=24, pady=18)
# # # # #         outer.pack()
# # # # #         header = tk.Frame(outer, bg=BG)
# # # # #         header.pack(fill="x", pady=(0, 15))
# # # # #         title = tk.Frame(header, bg=BG)
# # # # #         title.pack(side="left")
# # # # #         tk.Label(title, text="SHIFT", bg=BG, fg=TEXT,
# # # # #                  font=("Consolas", 27, "bold")).pack(side="left")
# # # # #         tk.Label(title, text="//ROOM", bg=BG, fg=TEAL,
# # # # #                  font=("Consolas", 27, "bold")).pack(side="left")
# # # # #         tk.Label(header, text="A CORRIDOR-SHIFTING PUZZLE", bg=BG, fg=MUTED,
# # # # #                  font=("Consolas", 10, "bold")).pack(side="right", pady=(16, 0))

# # # # #         body = tk.Frame(outer, bg=BG)
# # # # #         body.pack()
# # # # #         self.canvas = tk.Canvas(body, width=BOARD_SIZE, height=BOARD_SIZE,
# # # # #                                 bg=BG, highlightthickness=0)
# # # # #         self.canvas.pack(side="left", padx=(0, 20))
# # # # #         self.panel = tk.Frame(body, bg=BG, width=310)
# # # # #         self.panel.pack(side="left", fill="y")
# # # # #         self.panel.pack_propagate(False)

# # # # #         self.stage_label = tk.Label(self.panel, text="", bg=BG, fg=TEAL,
# # # # #                                     font=("Consolas", 10, "bold"), anchor="w")
# # # # #         self.stage_label.pack(fill="x", pady=(2, 5))
# # # # #         self.level_title = tk.Label(self.panel, text="", bg=BG, fg=TEXT,
# # # # #                                     font=("Consolas", 20, "bold"), anchor="w", wraplength=300)
# # # # #         self.level_title.pack(fill="x")

# # # # #         stat = tk.Frame(self.panel, bg=PANEL, padx=14, pady=12)
# # # # #         stat.pack(fill="x", pady=(15, 12))
# # # # #         tk.Label(stat, text="MOVES / PAR", bg=PANEL, fg=MUTED,
# # # # #                  font=("Consolas", 9, "bold")).pack(side="left")
# # # # #         self.moves_label = tk.Label(stat, text="00", bg=PANEL, fg=TEAL,
# # # # #                                     font=("Consolas", 21, "bold"))
# # # # #         self.moves_label.pack(side="right")

# # # # #         tk.Label(self.panel, text="HOW TO PLAY", bg=BG, fg=PURPLE,
# # # # #                  font=("Consolas", 10, "bold"), anchor="w").pack(fill="x", pady=(5, 7))
# # # # #         rules = ("Move into an open room. That corridor slides one room\n"
# # # # #                  "back the other way. Walls split corridors and stay put.\n\n"
# # # # #                  "Catch the glowing exit as the rooms shift.")
# # # # #         tk.Label(self.panel, text=rules, bg=BG, fg=TEXT, justify="left",
# # # # #                  font=("Segoe UI", 10), anchor="w", wraplength=300).pack(fill="x")

# # # # #         tk.Label(self.panel, text="LEVEL SELECT", bg=BG, fg=PURPLE,
# # # # #                  font=("Consolas", 10, "bold"), anchor="w").pack(fill="x", pady=(20, 8))
# # # # #         self.level_canvas = tk.Canvas(self.panel, width=306, height=108,
# # # # #                                       bg=BG, highlightthickness=0)
# # # # #         self.level_canvas.pack(fill="x")
# # # # #         self.level_canvas.bind("<Button-1>", self.pick_level)

# # # # #         self.hint_box = tk.Frame(self.panel, bg=PANEL, padx=13, pady=11)
# # # # #         self.hint_box.pack(fill="x", pady=(12, 0))
# # # # #         tk.Label(self.hint_box, text="CURRENT TRANSMISSION", bg=PANEL,
# # # # #                  fg=MUTED, font=("Consolas", 8, "bold"), anchor="w").pack(fill="x")
# # # # #         self.hint_label = tk.Label(self.hint_box, text="", bg=PANEL, fg=TEXT,
# # # # #                                    font=("Segoe UI", 10), justify="left", anchor="w",
# # # # #                                    wraplength=280, height=2)
# # # # #         self.hint_label.pack(fill="x", pady=(5, 0))

# # # # #         bottom = tk.Frame(self.panel, bg=BG)
# # # # #         bottom.pack(fill="x", side="bottom", pady=(12, 0))
# # # # #         self.action_button = tk.Button(bottom, text="RESTART   [R]", command=self.reset_level,
# # # # #             bg=PANEL_2, fg=TEXT, activebackground="#263957", activeforeground=TEXT,
# # # # #             relief="flat", padx=12, pady=9, font=("Consolas", 9, "bold"), cursor="hand2")
# # # # #         self.action_button.pack(side="left", fill="x", expand=True, padx=(0, 6))
# # # # #         self.next_button = tk.Button(bottom, text="NEXT LEVEL  [ENTER]", command=self.next_level,
# # # # #             bg="#164438", fg=TEAL, activebackground="#205946", activeforeground=TEXT,
# # # # #             relief="flat", padx=10, pady=9, font=("Consolas", 9, "bold"), cursor="hand2",
# # # # #             state="disabled")
# # # # #         self.next_button.pack(side="left", fill="x", expand=True)

# # # # #         self.status_label = tk.Label(outer, text="", bg=BG, fg=TEAL,
# # # # #                                      font=("Consolas", 9, "bold"), anchor="w")
# # # # #         self.status_label.pack(fill="x", pady=(10, 0))

# # # # #     def cell_xy(self, r, c):
# # # # #         return PAD + c * (CELL + GAP), PAD + r * (CELL + GAP)

# # # # #     def draw_tile(self, r, c, tile_id, shift=None):
# # # # #         x, y = self.cell_xy(r, c)
# # # # #         if shift:
# # # # #             axis, fixed, lo, hi, direction, progress = (shift[k] for k in
# # # # #                 ("axis", "fixed", "lo", "hi", "direction", "progress"))
# # # # #             moving = (r == fixed) if axis == "row" else (c == fixed)
# # # # #             index = c if axis == "row" else r
# # # # #             if moving and lo <= index <= hi:
# # # # #                 raw = index + direction * progress
# # # # #                 length = hi - lo + 1
# # # # #                 positions = [raw]
# # # # #                 if raw < lo:
# # # # #                     positions.append(raw + length)
# # # # #                 elif raw > hi:
# # # # #                     positions.append(raw - length)
# # # # #                 for pos in positions:
# # # # #                     if axis == "row":
# # # # #                         px = x + (pos - c) * (CELL + GAP)
# # # # #                         py = y
# # # # #                     else:
# # # # #                         px = x
# # # # #                         py = y + (pos - r) * (CELL + GAP)
# # # # #                     if lo - 0.9 <= pos <= hi + 0.9:
# # # # #                         self.draw_room(px, py, tile_id)
# # # # #                 return
# # # # #         self.draw_room(x, y, tile_id)

# # # # #     def draw_room(self, x, y, tile_id):
# # # # #         self.canvas.create_rectangle(x, y, x + CELL, y + CELL,
# # # # #             fill=ROOM_COLORS[tile_id], outline="#2e4963", width=1)
# # # # #         self.draw_glyph(x, y, tile_id)

# # # # #     def draw_glyph(self, x, y, tile_id):
# # # # #         # Thin traces, nodes and a moving color tile give the board a sci-fi console look.
# # # # #         accent = ["#4a9ac0", "#42aa9b", "#8270c5", "#59a982"][tile_id]
# # # # #         cx, cy = x + CELL/2, y + CELL/2
# # # # #         self.canvas.create_oval(cx-19, cy-19, cx+19, cy+19,
# # # # #                                 outline=accent, width=2)
# # # # #         self.canvas.create_oval(cx-4, cy-4, cx+4, cy+4,
# # # # #                                 fill=accent, outline="")
# # # # #         self.canvas.create_line(cx-30, cy, cx-21, cy, fill=accent, width=2)
# # # # #         self.canvas.create_line(cx+21, cy, cx+30, cy, fill=accent, width=2)
# # # # #         self.canvas.create_line(cx, cy-30, cx, cy-21, fill=accent, width=2)
# # # # #         self.canvas.create_line(cx, cy+21, cx, cy+30, fill=accent, width=2)
# # # # #         self.canvas.create_text(x+11, y+10, text=f"{tile_id+1:02}", anchor="nw",
# # # # #                                 fill="#7590aa", font=("Consolas", 7, "bold"))

# # # # #     def draw_board(self):
# # # # #         self.canvas.delete("all")
# # # # #         self.canvas.create_rectangle(4, 4, BOARD_SIZE-4, BOARD_SIZE-4,
# # # # #                                      fill="#0b1220", outline="#1c2b40", width=2)
# # # # #         shift = self.animation if self.animation and self.animation["kind"] == "shift" else None
# # # # #         for r in range(N):
# # # # #             for c in range(N):
# # # # #                 x, y = self.cell_xy(r, c)
# # # # #                 if self.floor[r][c] == "#":
# # # # #                     self.canvas.create_rectangle(x, y, x+CELL, y+CELL,
# # # # #                         fill="#101725", outline="#27334a", width=2)
# # # # #                     self.canvas.create_line(x+24, y+24, x+CELL-24, y+CELL-24,
# # # # #                                             fill="#344057", width=3)
# # # # #                     self.canvas.create_line(x+CELL-24, y+24, x+24, y+CELL-24,
# # # # #                                             fill="#344057", width=3)
# # # # #                     self.canvas.create_oval(x+CELL/2-3, y+CELL/2-3,
# # # # #                                             x+CELL/2+3, y+CELL/2+3,
# # # # #                                             fill="#58647b", outline="")
# # # # #                 else:
# # # # #                     self.canvas.create_rectangle(x, y, x+CELL, y+CELL,
# # # # #                         fill="#111b2a", outline="#1e3044", width=1)
# # # # #                     tile_id = self.tiles[r][c]
# # # # #                     if shift:
# # # # #                         if shift["axis"] == "row" and r == shift["fixed"] and shift["lo"] <= c <= shift["hi"]:
# # # # #                             tile_id = shift["old_tiles"][r][c]
# # # # #                         elif shift["axis"] == "col" and c == shift["fixed"] and shift["lo"] <= r <= shift["hi"]:
# # # # #                             tile_id = shift["old_tiles"][r][c]
# # # # #                     self.draw_tile(r, c, tile_id, shift)

# # # # #         # Keep blockers visually fixed above any room tiles sliding past them.
# # # # #         for r in range(N):
# # # # #             for c in range(N):
# # # # #                 if self.floor[r][c] == "#":
# # # # #                     x, y = self.cell_xy(r, c)
# # # # #                     self.canvas.create_rectangle(x, y, x+CELL, y+CELL,
# # # # #                         fill="#101725", outline="#27334a", width=2)
# # # # #                     self.canvas.create_line(x+24, y+24, x+CELL-24, y+CELL-24,
# # # # #                                             fill="#344057", width=3)
# # # # #                     self.canvas.create_line(x+CELL-24, y+24, x+24, y+CELL-24,
# # # # #                                             fill="#344057", width=3)
# # # # #                     self.canvas.create_oval(x+CELL/2-3, y+CELL/2-3,
# # # # #                                             x+CELL/2+3, y+CELL/2+3,
# # # # #                                             fill="#58647b", outline="")

# # # # #         # The start beacon stays where this run began.
# # # # #         sr, sc = LEVELS[self.level_index]["start"]
# # # # #         sx, sy = self.cell_xy(sr, sc)
# # # # #         self.canvas.create_text(sx+10, sy+CELL-10, text="IN",
# # # # #             anchor="sw", fill="#d3a9ff", font=("Consolas", 8, "bold"))

# # # # #         er, ec = self.exit
# # # # #         if shift:
# # # # #             axis, fixed, lo, hi, direction, progress = (shift[k] for k in
# # # # #                 ("axis", "fixed", "lo", "hi", "direction", "progress"))
# # # # #             er, ec = shift["old_exit"]
# # # # #             moving = (er == fixed) if axis == "row" else (ec == fixed)
# # # # #             along = ec if axis == "row" else er
# # # # #             if moving and lo <= along <= hi:
# # # # #                 along_pos = along + direction * progress
# # # # #                 length = hi - lo + 1
# # # # #                 if along_pos < lo:
# # # # #                     along_pos += length
# # # # #                 elif along_pos > hi:
# # # # #                     along_pos -= length
# # # # #                 if axis == "row": er, ec = er, along_pos
# # # # #                 else: er, ec = along_pos, ec
# # # # #         ex, ey = self.cell_xy(er, ec)
# # # # #         pulse = 2 + 2 * (0.5 + 0.5 * math.sin(self.pulse))
# # # # #         self.canvas.create_oval(ex+20-pulse, ey+20-pulse, ex+CELL-20+pulse,
# # # # #                                 ey+CELL-20+pulse, outline="#7548ad", width=3)
# # # # #         self.canvas.create_oval(ex+27, ey+27, ex+CELL-27, ey+CELL-27,
# # # # #                                 fill="#281e48", outline=PURPLE, width=3)
# # # # #         self.canvas.create_oval(ex+37, ey+37, ex+CELL-37, ey+CELL-37,
# # # # #                                 fill=PINK, outline="#ffe3f5", width=2)
# # # # #         self.canvas.create_text(ex+CELL/2, ey+12, text="EXIT", fill="#f3d9ff",
# # # # #                                 font=("Consolas", 7, "bold"))

# # # # #         pr, pc = self.player
# # # # #         if self.player_motion:
# # # # #             m = self.player_motion
# # # # #             t = m["progress"]
# # # # #             t = t*t*(3-2*t)
# # # # #             pr = m["from"][0] + (m["to"][0]-m["from"][0]) * t
# # # # #             pc = m["from"][1] + (m["to"][1]-m["from"][1]) * t
# # # # #         px = PAD + pc*(CELL+GAP) + CELL/2
# # # # #         py = PAD + pr*(CELL+GAP) + CELL/2
# # # # #         glow = 4 + 2 * (0.5 + 0.5 * math.sin(self.pulse + 1.2))
# # # # #         self.canvas.create_oval(px-20-glow, py-20-glow, px+20+glow, py+20+glow,
# # # # #                                 fill="#18493f", outline="#327d6b", width=2)
# # # # #         self.canvas.create_oval(px-17, py-17, px+17, py+17,
# # # # #                                 fill=TEAL, outline="#d6fff4", width=2)
# # # # #         self.canvas.create_oval(px-5, py-5, px+5, py+5,
# # # # #                                 fill="#effffb", outline="")

# # # # #         spec = LEVELS[self.level_index]
# # # # #         self.stage_label.config(text=f"STAGE {self.level_index+1:02}  /  {len(LEVELS):02}")
# # # # #         self.level_title.config(text=spec["name"])
# # # # #         self.moves_label.config(text=f"{self.moves:02} / {spec['par']:02}")
# # # # #         self.hint_label.config(text=spec["hint"])
# # # # #         self.status_label.config(text=self.message, fg=self.message_color)
# # # # #         self.draw_level_select()

# # # # #     def draw_level_select(self):
# # # # #         c = self.level_canvas
# # # # #         c.delete("all")
# # # # #         for i in range(len(LEVELS)):
# # # # #             col, row = i % 4, i // 4
# # # # #             x, y = 2 + col*75, 2 + row*49
# # # # #             unlocked = i <= self.unlocked
# # # # #             selected = i == self.level_index
# # # # #             completed = i in self.completed
# # # # #             fill = "#1d3b3a" if selected else (PANEL_2 if unlocked else "#111723")
# # # # #             outline = TEAL if selected else ("#34506b" if unlocked else "#202a39")
# # # # #             c.create_rectangle(x, y, x+68, y+40, fill=fill, outline=outline, width=2)
# # # # #             label = "✓" if completed else (f"{i+1:02}" if unlocked else "· ·")
# # # # #             c.create_text(x+34, y+20, text=label,
# # # # #                 fill=TEAL if completed or selected else (TEXT if unlocked else "#59667a"),
# # # # #                 font=("Consolas", 12, "bold"))

# # # # #     def pick_level(self, event):
# # # # #         col = max(0, min(3, (event.x-2)//75))
# # # # #         row = max(0, min(1, (event.y-2)//49))
# # # # #         index = int(row*4+col)
# # # # #         if index <= self.unlocked and index < len(LEVELS) and not self.busy:
# # # # #             self.load_level(index)
# # # # #             self.message = "STAGE LOADED. FIND THE EXIT."
# # # # #             self.message_color = TEAL
# # # # #             self.next_button.config(state="disabled", text="NEXT LEVEL  [ENTER]")
# # # # #             self.draw_board()

# # # # #     def find_segment(self, r, c, dr, dc):
# # # # #         if dc:
# # # # #             lo = hi = c
# # # # #             while lo > 0 and self.floor[r][lo-1] != "#": lo -= 1
# # # # #             while hi < N-1 and self.floor[r][hi+1] != "#": hi += 1
# # # # #             return "row", r, lo, hi
# # # # #         lo = hi = r
# # # # #         while lo > 0 and self.floor[lo-1][c] != "#": lo -= 1
# # # # #         while hi < N-1 and self.floor[hi+1][c] != "#": hi += 1
# # # # #         return "col", c, lo, hi

# # # # #     def move(self, dr, dc):
# # # # #         if self.busy or self.won:
# # # # #             return
# # # # #         r, c = self.player
# # # # #         nr, nc = r+dr, c+dc
# # # # #         if not (0 <= nr < N and 0 <= nc < N) or self.floor[nr][nc] == "#":
# # # # #             self.message = "WALL BLOCKED THAT MOVE. TRY ANOTHER LANE."
# # # # #             self.message_color = PINK
# # # # #             self.draw_board()
# # # # #             self.root.after(550, self.clear_status)
# # # # #             return
# # # # #         self.busy = True
# # # # #         self.last_move_delta = (dr, dc)
# # # # #         self.last_shift_direction = -dc if dc else -dr
# # # # #         self.moves += 1
# # # # #         self.message = "ROOM SHIFT INCOMING..."
# # # # #         self.message_color = BLUE
# # # # #         self.player_motion = {"from": (r, c), "to": (nr, nc), "progress": 0.0}
# # # # #         self.draw_board()
# # # # #         self.animate_player(0)

# # # # #     def animate_player(self, frame):
# # # # #         steps = 8
# # # # #         if frame <= steps:
# # # # #             self.player_motion["progress"] = frame / steps
# # # # #             self.draw_board()
# # # # #             self.root.after(16, lambda: self.animate_player(frame+1))
# # # # #             return
# # # # #         self.player = self.player_motion["to"]
# # # # #         self.player_motion = None
# # # # #         self.begin_shift()

# # # # #     def begin_shift(self):
# # # # #         r, c = self.player
# # # # #         # Direction opposite the player's step, within the open corridor segment.
# # # # #         # The previous position is recoverable from the final movement destination.
# # # # #         # Store last direction from the animated move before clearing it.
# # # # #         # Direction is assigned by move() below.
# # # # #         direction = self.last_shift_direction
# # # # #         axis, fixed, lo, hi = self.find_segment(r, c, *self.last_move_delta)
# # # # #         old_tiles = [row[:] for row in self.tiles]
# # # # #         line = self.tiles[r][lo:hi+1] if axis == "row" else [self.tiles[i][c] for i in range(lo, hi+1)]
# # # # #         old_exit = self.exit
# # # # #         new_line = line[-direction:] + line[:-direction]
# # # # #         # direction is +1 for right/down and -1 for left/up; list rotation follows it.
# # # # #         if axis == "row":
# # # # #             self.tiles[r][lo:hi+1] = new_line
# # # # #         else:
# # # # #             for i, value in enumerate(new_line): self.tiles[lo+i][c] = value
# # # # #         er, ec = self.exit
# # # # #         if axis == "row" and er == r and lo <= ec <= hi:
# # # # #             ec = lo + ((ec-lo+direction) % (hi-lo+1))
# # # # #         elif axis == "col" and ec == c and lo <= er <= hi:
# # # # #             er = lo + ((er-lo+direction) % (hi-lo+1))
# # # # #         self.exit = (er, ec)
# # # # #         self.animation = {"kind": "shift", "axis": axis, "fixed": fixed,
# # # # #                           "lo": lo, "hi": hi, "direction": direction,
# # # # #                           "progress": 0.0, "old_exit": old_exit,
# # # # #                           "old_tiles": old_tiles}
# # # # #         self.draw_board()
# # # # #         self.animate_shift(0)

# # # # #     def animate_shift(self, frame):
# # # # #         steps = 11
# # # # #         if frame <= steps:
# # # # #             t = frame / steps
# # # # #             self.animation["progress"] = t*t*(3-2*t)
# # # # #             self.draw_board()
# # # # #             self.root.after(18, lambda: self.animate_shift(frame+1))
# # # # #             return
# # # # #         self.animation = None
# # # # #         self.busy = False
# # # # #         if self.player == self.exit:
# # # # #             self.won = True
# # # # #             self.completed.add(self.level_index)
# # # # #             self.unlocked = min(len(LEVELS)-1, max(self.unlocked, self.level_index+1))
# # # # #             self.message = "EXIT CAUGHT! NICE SHIFT."
# # # # #             self.message_color = TEAL
# # # # #             if self.level_index + 1 < len(LEVELS):
# # # # #                 self.next_button.config(state="normal", text="NEXT LEVEL  [ENTER]")
# # # # #             else:
# # # # #                 self.next_button.config(state="disabled", text="ALL STAGES CLEARED")
# # # # #         else:
# # # # #             self.message = "CORRIDOR SHIFTED. WHERE WILL THE EXIT GO NEXT?"
# # # # #             self.message_color = BLUE
# # # # #         self.draw_board()

# # # # #     def clear_status(self):
# # # # #         if not self.busy and self.level_index not in self.completed:
# # # # #             self.message = LEVELS[self.level_index]["hint"].upper()
# # # # #             self.message_color = TEAL
# # # # #             self.draw_board()

# # # # #     def reset_level(self):
# # # # #         self.load_level(self.level_index)
# # # # #         self.message = "STAGE RESET. TRY A NEW ROUTE."
# # # # #         self.message_color = TEAL
# # # # #         self.next_button.config(state="disabled", text="NEXT LEVEL  [ENTER]")
# # # # #         self.draw_board()

# # # # #     def next_level(self):
# # # # #         if self.level_index in self.completed and self.level_index+1 < len(LEVELS):
# # # # #             self.load_level(self.level_index+1)
# # # # #             self.message = "NEW STAGE LOADED. YOU'VE GOT THIS."
# # # # #             self.message_color = TEAL
# # # # #             self.next_button.config(state="disabled", text="NEXT LEVEL  [ENTER]")
# # # # #             self.draw_board()

# # # # #     def animate_idle(self):
# # # # #         self.pulse += 0.19
# # # # #         self.draw_board()
# # # # #         self.root.after(65, self.animate_idle)

# # # # # if __name__ == "__main__":
# # # # #     root = tk.Tk()
# # # # #     game = ShiftRoom(root)
# # # # #     root.mainloop()

# # # # # --------------------------------------------------------------------------------------------

# # # # import math
# # # # import tkinter as tk

# # # # # SHIFT//ROOM — neon corridor puzzler, built with Python's standard library.

# # # # LEVELS = [
# # # #     {
# # # #         "name": "BOOT SEQUENCE", "hint": "Two right steps. Watch the exit slide toward you.",
# # # #         "map": ["....."] * 5, "start": (2, 0), "exit": (2, 4), "par": 2,
# # # #     },
# # # #     {
# # # #         "name": "SPLIT DECISION", "hint": "Walls split corridors. Turn around the middle block.",
# # # #         "map": ["#....", "..#.#", ".....", "#.#..", ".#..."],
# # # #         "start": (2, 4), "exit": (2, 1), "par": 4,
# # # #     },
# # # #     {
# # # #         "name": "CROSS CURRENT", "hint": "Use the vertical lane to pull the exit into reach.",
# # # #         "map": [".#...", ".....", "#.#.#", "#.#..", "....."],
# # # #         "start": (2, 3), "exit": (3, 4), "par": 7,
# # # #     },
# # # #     {
# # # #         "name": "THE DETOUR", "hint": "A short corridor can sling the exit around a corner.",
# # # #         "map": [".....", ".....", ".#.#.", "..#..", "...##"],
# # # #         "start": (3, 1), "exit": (3, 4), "par": 8,
# # # #     },
# # # #     {
# # # #         "name": "ECHO CHAMBER", "hint": "Plan two turns ahead. Every move shifts a whole lane.",
# # # #         "map": [".....", ".....", "##...", "..#..", "....."],
# # # #         "start": (2, 4), "exit": (3, 1), "par": 11,
# # # #     },
# # # #     {
# # # #         "name": "NARROW SIGNAL", "hint": "Read the gaps. The exit can move through crossings.",
# # # #         "map": ["#....", "#.#..", "..###", ".#...", "....."],
# # # #         "start": (4, 2), "exit": (0, 4), "par": 13,
# # # #     },
# # # #     {
# # # #         "name": "OFFSET ENGINE", "hint": "Several lanes interact. Watch where the portal will land.",
# # # #         "map": ["...##", "..#..", ".#..#", "..#..", "#...."],
# # # #         "start": (3, 3), "exit": (1, 1), "par": 14,
# # # #     },
# # # #     {
# # # #         "name": "FINAL FLUX", "hint": "The whole board is in play. Think, shift, repeat.",
# # # #         "map": ["#....", "..#..", ".#...", ".....", ".#..."],
# # # #         "start": (3, 3), "exit": (1, 1), "par": 16,
# # # #     },
# # # # ]

# # # # N = 5
# # # # CELL = 92
# # # # GAP = 9
# # # # PAD = 18
# # # # BOARD_SIZE = PAD * 2 + N * CELL + (N - 1) * GAP
# # # # BG = "#090d16"
# # # # PANEL = "#111a29"
# # # # PANEL_2 = "#172337"
# # # # TEXT = "#edf4ff"
# # # # MUTED = "#91a1ba"
# # # # TEAL = "#65f7d1"
# # # # PINK = "#ff68c8"
# # # # PURPLE = "#a58bff"
# # # # BLUE = "#65b8ff"
# # # # ROOM_COLORS = ["#173047", "#1b3540", "#252c49", "#203a36"]

# # # # class ShiftRoom:
# # # #     def __init__(self, root):
# # # #         self.root = root
# # # #         root.title("SHIFT//ROOM  |  A corridor-shifting puzzle")
# # # #         root.configure(bg=BG)
# # # #         root.resizable(False, False)
# # # #         self.level_index = 0
# # # #         self.unlocked = 0
# # # #         self.completed = set()
# # # #         self.busy = False
# # # #         self.animation = None
# # # #         self.player_motion = None
# # # #         self.moves = 0
# # # #         self.won = False
# # # #         self.pulse = 0
# # # #         self.message = "READY WHEN YOU ARE."
# # # #         self.message_color = TEAL
# # # #         self.load_level(0)
# # # #         self.build_ui()
# # # #         self.draw_board()
# # # #         self.root.bind("<Up>", lambda _e: self.move(-1, 0))
# # # #         self.root.bind("<Down>", lambda _e: self.move(1, 0))
# # # #         self.root.bind("<Left>", lambda _e: self.move(0, -1))
# # # #         self.root.bind("<Right>", lambda _e: self.move(0, 1))
# # # #         self.root.bind("<w>", lambda _e: self.move(-1, 0))
# # # #         self.root.bind("<s>", lambda _e: self.move(1, 0))
# # # #         self.root.bind("<a>", lambda _e: self.move(0, -1))
# # # #         self.root.bind("<d>", lambda _e: self.move(0, 1))
# # # #         self.root.bind("<r>", lambda _e: self.reset_level())
# # # #         self.root.bind("<Return>", lambda _e: self.next_level())
# # # #         self.animate_idle()

# # # #     def load_level(self, index):
# # # #         self.level_index = index
# # # #         spec = LEVELS[index]
# # # #         self.floor = [list(row) for row in spec["map"]]
# # # #         self.tiles = [[(r * 3 + c * 2 + index) % len(ROOM_COLORS)
# # # #                        for c in range(N)] for r in range(N)]
# # # #         self.player = spec["start"]
# # # #         self.exit = spec["exit"]
# # # #         self.moves = 0
# # # #         self.won = False
# # # #         self.busy = False
# # # #         self.animation = None
# # # #         self.player_motion = None
# # # #         self.message = spec["hint"].upper()
# # # #         self.message_color = TEAL

# # # #     def build_ui(self):
# # # #         outer = tk.Frame(self.root, bg=BG, padx=24, pady=18)
# # # #         outer.pack()
# # # #         header = tk.Frame(outer, bg=BG)
# # # #         header.pack(fill="x", pady=(0, 15))
# # # #         title = tk.Frame(header, bg=BG)
# # # #         title.pack(side="left")
# # # #         tk.Label(title, text="SHIFT", bg=BG, fg=TEXT,
# # # #                  font=("Consolas", 27, "bold")).pack(side="left")
# # # #         tk.Label(title, text="//ROOM", bg=BG, fg=TEAL,
# # # #                  font=("Consolas", 27, "bold")).pack(side="left")
# # # #         tk.Label(header, text="A CORRIDOR-SHIFTING PUZZLE", bg=BG, fg=MUTED,
# # # #                  font=("Consolas", 10, "bold")).pack(side="right", pady=(16, 0))

# # # #         body = tk.Frame(outer, bg=BG)
# # # #         body.pack()
# # # #         self.canvas = tk.Canvas(body, width=BOARD_SIZE, height=BOARD_SIZE,
# # # #                                 bg=BG, highlightthickness=0)
# # # #         self.canvas.pack(side="left", padx=(0, 20))
# # # #         self.panel = tk.Frame(body, bg=BG, width=310)
# # # #         self.panel.pack(side="left", fill="y")
# # # #         self.panel.pack_propagate(False)

# # # #         self.stage_label = tk.Label(self.panel, text="", bg=BG, fg=TEAL,
# # # #                                     font=("Consolas", 10, "bold"), anchor="w")
# # # #         self.stage_label.pack(fill="x", pady=(2, 5))
# # # #         self.level_title = tk.Label(self.panel, text="", bg=BG, fg=TEXT,
# # # #                                     font=("Consolas", 20, "bold"), anchor="w", wraplength=300)
# # # #         self.level_title.pack(fill="x")

# # # #         stat = tk.Frame(self.panel, bg=PANEL, padx=14, pady=12)
# # # #         stat.pack(fill="x", pady=(15, 12))
# # # #         tk.Label(stat, text="MOVES / PAR", bg=PANEL, fg=MUTED,
# # # #                  font=("Consolas", 9, "bold")).pack(side="left")
# # # #         self.moves_label = tk.Label(stat, text="00", bg=PANEL, fg=TEAL,
# # # #                                     font=("Consolas", 21, "bold"))
# # # #         self.moves_label.pack(side="right")

# # # #         tk.Label(self.panel, text="HOW TO PLAY", bg=BG, fg=PURPLE,
# # # #                  font=("Consolas", 10, "bold"), anchor="w").pack(fill="x", pady=(5, 7))
# # # #         rules = ("Move into an open room. That corridor slides one room\n"
# # # #                  "back the other way. Walls split corridors and stay put.\n\n"
# # # #                  "Catch the glowing exit as the rooms shift.")
# # # #         tk.Label(self.panel, text=rules, bg=BG, fg=TEXT, justify="left",
# # # #                  font=("Segoe UI", 10), anchor="w", wraplength=300).pack(fill="x")

# # # #         tk.Label(self.panel, text="LEVEL SELECT", bg=BG, fg=PURPLE,
# # # #                  font=("Consolas", 10, "bold"), anchor="w").pack(fill="x", pady=(20, 8))
# # # #         self.level_canvas = tk.Canvas(self.panel, width=306, height=108,
# # # #                                       bg=BG, highlightthickness=0)
# # # #         self.level_canvas.pack(fill="x")
# # # #         self.level_canvas.bind("<Button-1>", self.pick_level)

# # # #         self.hint_box = tk.Frame(self.panel, bg=PANEL, padx=13, pady=11)
# # # #         self.hint_box.pack(fill="x", pady=(12, 0))
# # # #         tk.Label(self.hint_box, text="CURRENT TRANSMISSION", bg=PANEL,
# # # #                  fg=MUTED, font=("Consolas", 8, "bold"), anchor="w").pack(fill="x")
# # # #         self.hint_label = tk.Label(self.hint_box, text="", bg=PANEL, fg=TEXT,
# # # #                                    font=("Segoe UI", 10), justify="left", anchor="w",
# # # #                                    wraplength=280, height=2)
# # # #         self.hint_label.pack(fill="x", pady=(5, 0))

# # # #         bottom = tk.Frame(self.panel, bg=BG)
# # # #         bottom.pack(fill="x", side="bottom", pady=(12, 0))
# # # #         self.action_button = tk.Button(bottom, text="RESTART   [R]", command=self.reset_level,
# # # #             bg=PANEL_2, fg=TEXT, activebackground="#263957", activeforeground=TEXT,
# # # #             relief="flat", padx=12, pady=9, font=("Consolas", 9, "bold"), cursor="hand2")
# # # #         self.action_button.pack(side="left", fill="x", expand=True, padx=(0, 6))
# # # #         self.next_button = tk.Button(bottom, text="NEXT LEVEL  [ENTER]", command=self.next_level,
# # # #             bg="#164438", fg=TEAL, activebackground="#205946", activeforeground=TEXT,
# # # #             relief="flat", padx=10, pady=9, font=("Consolas", 9, "bold"), cursor="hand2",
# # # #             state="disabled")
# # # #         self.next_button.pack(side="left", fill="x", expand=True)

# # # #         self.status_label = tk.Label(outer, text="", bg=BG, fg=TEAL,
# # # #                                      font=("Consolas", 9, "bold"), anchor="w")
# # # #         self.status_label.pack(fill="x", pady=(10, 0))

# # # #     def cell_xy(self, r, c):
# # # #         return PAD + c * (CELL + GAP), PAD + r * (CELL + GAP)

# # # #     def draw_tile(self, r, c, tile_id, shift=None):
# # # #         x, y = self.cell_xy(r, c)
# # # #         if shift:
# # # #             axis, fixed, lo, hi, direction, progress = (shift[k] for k in
# # # #                 ("axis", "fixed", "lo", "hi", "direction", "progress"))
# # # #             moving = (r == fixed) if axis == "row" else (c == fixed)
# # # #             index = c if axis == "row" else r
# # # #             if moving and lo <= index <= hi:
# # # #                 raw = index + direction * progress
# # # #                 length = hi - lo + 1
# # # #                 positions = [raw]
# # # #                 if raw < lo:
# # # #                     positions.append(raw + length)
# # # #                 elif raw > hi:
# # # #                     positions.append(raw - length)
# # # #                 for pos in positions:
# # # #                     if axis == "row":
# # # #                         px = x + (pos - c) * (CELL + GAP)
# # # #                         py = y
# # # #                     else:
# # # #                         px = x
# # # #                         py = y + (pos - r) * (CELL + GAP)
# # # #                     if lo - 0.9 <= pos <= hi + 0.9:
# # # #                         self.draw_room(px, py, tile_id)
# # # #                 return
# # # #         self.draw_room(x, y, tile_id)

# # # #     def draw_room(self, x, y, tile_id):
# # # #         self.canvas.create_rectangle(x, y, x + CELL, y + CELL,
# # # #             fill=ROOM_COLORS[tile_id], outline="#2e4963", width=1)
# # # #         self.draw_glyph(x, y, tile_id)

# # # #     def draw_glyph(self, x, y, tile_id):
# # # #         # Thin traces, nodes and a moving color tile give the board a sci-fi console look.
# # # #         accent = ["#4a9ac0", "#42aa9b", "#8270c5", "#59a982"][tile_id]
# # # #         cx, cy = x + CELL/2, y + CELL/2
# # # #         self.canvas.create_oval(cx-19, cy-19, cx+19, cy+19,
# # # #                                 outline=accent, width=2)
# # # #         self.canvas.create_oval(cx-4, cy-4, cx+4, cy+4,
# # # #                                 fill=accent, outline="")
# # # #         self.canvas.create_line(cx-30, cy, cx-21, cy, fill=accent, width=2)
# # # #         self.canvas.create_line(cx+21, cy, cx+30, cy, fill=accent, width=2)
# # # #         self.canvas.create_line(cx, cy-30, cx, cy-21, fill=accent, width=2)
# # # #         self.canvas.create_line(cx, cy+21, cx, cy+30, fill=accent, width=2)
# # # #         self.canvas.create_text(x+11, y+10, text=f"{tile_id+1:02}", anchor="nw",
# # # #                                 fill="#7590aa", font=("Consolas", 7, "bold"))

# # # #     def draw_board(self):
# # # #         self.canvas.delete("all")
# # # #         self.canvas.create_rectangle(4, 4, BOARD_SIZE-4, BOARD_SIZE-4,
# # # #                                      fill="#0b1220", outline="#1c2b40", width=2)
# # # #         shift = self.animation if self.animation and self.animation["kind"] == "shift" else None
# # # #         for r in range(N):
# # # #             for c in range(N):
# # # #                 x, y = self.cell_xy(r, c)
# # # #                 if self.floor[r][c] == "#":
# # # #                     self.canvas.create_rectangle(x, y, x+CELL, y+CELL,
# # # #                         fill="#101725", outline="#27334a", width=2)
# # # #                     self.canvas.create_line(x+24, y+24, x+CELL-24, y+CELL-24,
# # # #                                             fill="#344057", width=3)
# # # #                     self.canvas.create_line(x+CELL-24, y+24, x+24, y+CELL-24,
# # # #                                             fill="#344057", width=3)
# # # #                     self.canvas.create_oval(x+CELL/2-3, y+CELL/2-3,
# # # #                                             x+CELL/2+3, y+CELL/2+3,
# # # #                                             fill="#58647b", outline="")
# # # #                 else:
# # # #                     self.canvas.create_rectangle(x, y, x+CELL, y+CELL,
# # # #                         fill="#111b2a", outline="#1e3044", width=1)
# # # #                     tile_id = self.tiles[r][c]
# # # #                     if shift:
# # # #                         if shift["axis"] == "row" and r == shift["fixed"] and shift["lo"] <= c <= shift["hi"]:
# # # #                             tile_id = shift["old_tiles"][r][c]
# # # #                         elif shift["axis"] == "col" and c == shift["fixed"] and shift["lo"] <= r <= shift["hi"]:
# # # #                             tile_id = shift["old_tiles"][r][c]
# # # #                     self.draw_tile(r, c, tile_id, shift)

# # # #         # Keep blockers visually fixed above any room tiles sliding past them.
# # # #         for r in range(N):
# # # #             for c in range(N):
# # # #                 if self.floor[r][c] == "#":
# # # #                     x, y = self.cell_xy(r, c)
# # # #                     self.canvas.create_rectangle(x, y, x+CELL, y+CELL,
# # # #                         fill="#101725", outline="#27334a", width=2)
# # # #                     self.canvas.create_line(x+24, y+24, x+CELL-24, y+CELL-24,
# # # #                                             fill="#344057", width=3)
# # # #                     self.canvas.create_line(x+CELL-24, y+24, x+24, y+CELL-24,
# # # #                                             fill="#344057", width=3)
# # # #                     self.canvas.create_oval(x+CELL/2-3, y+CELL/2-3,
# # # #                                             x+CELL/2+3, y+CELL/2+3,
# # # #                                             fill="#58647b", outline="")

# # # #         # The start beacon stays where this run began.
# # # #         sr, sc = LEVELS[self.level_index]["start"]
# # # #         sx, sy = self.cell_xy(sr, sc)
# # # #         self.canvas.create_text(sx+10, sy+CELL-10, text="IN",
# # # #             anchor="sw", fill="#d3a9ff", font=("Consolas", 8, "bold"))

# # # #         er, ec = self.exit
# # # #         if shift:
# # # #             axis, fixed, lo, hi, direction, progress = (shift[k] for k in
# # # #                 ("axis", "fixed", "lo", "hi", "direction", "progress"))
# # # #             er, ec = shift["old_exit"]
# # # #             moving = (er == fixed) if axis == "row" else (ec == fixed)
# # # #             along = ec if axis == "row" else er
# # # #             if moving and lo <= along <= hi:
# # # #                 along_pos = along + direction * progress
# # # #                 length = hi - lo + 1
# # # #                 if along_pos < lo:
# # # #                     along_pos += length
# # # #                 elif along_pos > hi:
# # # #                     along_pos -= length
# # # #                 if axis == "row": er, ec = er, along_pos
# # # #                 else: er, ec = along_pos, ec
# # # #         ex, ey = self.cell_xy(er, ec)
# # # #         pulse = 2 + 2 * (0.5 + 0.5 * math.sin(self.pulse))
# # # #         self.canvas.create_oval(ex+20-pulse, ey+20-pulse, ex+CELL-20+pulse,
# # # #                                 ey+CELL-20+pulse, outline="#7548ad", width=3,
# # # #                                 tags=("exit_pulse",))
# # # #         self.canvas.create_oval(ex+27, ey+27, ex+CELL-27, ey+CELL-27,
# # # #                                 fill="#281e48", outline=PURPLE, width=3)
# # # #         self.canvas.create_oval(ex+37, ey+37, ex+CELL-37, ey+CELL-37,
# # # #                                 fill=PINK, outline="#ffe3f5", width=2)
# # # #         self.canvas.create_text(ex+CELL/2, ey+12, text="EXIT", fill="#f3d9ff",
# # # #                                 font=("Consolas", 7, "bold"))

# # # #         pr, pc = self.player
# # # #         if self.player_motion:
# # # #             m = self.player_motion
# # # #             t = m["progress"]
# # # #             t = t*t*(3-2*t)
# # # #             pr = m["from"][0] + (m["to"][0]-m["from"][0]) * t
# # # #             pc = m["from"][1] + (m["to"][1]-m["from"][1]) * t
# # # #         px = PAD + pc*(CELL+GAP) + CELL/2
# # # #         py = PAD + pr*(CELL+GAP) + CELL/2
# # # #         glow = 4 + 2 * (0.5 + 0.5 * math.sin(self.pulse + 1.2))
# # # #         self.canvas.create_oval(px-20-glow, py-20-glow, px+20+glow, py+20+glow,
# # # #                                 fill="#18493f", outline="#327d6b", width=2)
# # # #         self.canvas.create_oval(px-17, py-17, px+17, py+17,
# # # #                                 fill=TEAL, outline="#d6fff4", width=2)
# # # #         self.canvas.create_oval(px-5, py-5, px+5, py+5,
# # # #                                 fill="#effffb", outline="")

# # # #         spec = LEVELS[self.level_index]
# # # #         self.stage_label.config(text=f"STAGE {self.level_index+1:02}  /  {len(LEVELS):02}")
# # # #         self.level_title.config(text=spec["name"])
# # # #         self.moves_label.config(text=f"{self.moves:02} / {spec['par']:02}")
# # # #         self.hint_label.config(text=spec["hint"])
# # # #         self.status_label.config(text=self.message, fg=self.message_color)
# # # #         self.draw_level_select()

# # # #     def draw_level_select(self):
# # # #         c = self.level_canvas
# # # #         c.delete("all")
# # # #         for i in range(len(LEVELS)):
# # # #             col, row = i % 4, i // 4
# # # #             x, y = 2 + col*75, 2 + row*49
# # # #             unlocked = i <= self.unlocked
# # # #             selected = i == self.level_index
# # # #             completed = i in self.completed
# # # #             fill = "#1d3b3a" if selected else (PANEL_2 if unlocked else "#111723")
# # # #             outline = TEAL if selected else ("#34506b" if unlocked else "#202a39")
# # # #             c.create_rectangle(x, y, x+68, y+40, fill=fill, outline=outline, width=2)
# # # #             label = "✓" if completed else (f"{i+1:02}" if unlocked else "· ·")
# # # #             c.create_text(x+34, y+20, text=label,
# # # #                 fill=TEAL if completed or selected else (TEXT if unlocked else "#59667a"),
# # # #                 font=("Consolas", 12, "bold"))

# # # #     def pick_level(self, event):
# # # #         col = max(0, min(3, (event.x-2)//75))
# # # #         row = max(0, min(1, (event.y-2)//49))
# # # #         index = int(row*4+col)
# # # #         if index <= self.unlocked and index < len(LEVELS) and not self.busy:
# # # #             self.load_level(index)
# # # #             self.message = "STAGE LOADED. FIND THE EXIT."
# # # #             self.message_color = TEAL
# # # #             self.next_button.config(state="disabled", text="NEXT LEVEL  [ENTER]")
# # # #             self.draw_board()

# # # #     def find_segment(self, r, c, dr, dc):
# # # #         if dc:
# # # #             lo = hi = c
# # # #             while lo > 0 and self.floor[r][lo-1] != "#": lo -= 1
# # # #             while hi < N-1 and self.floor[r][hi+1] != "#": hi += 1
# # # #             return "row", r, lo, hi
# # # #         lo = hi = r
# # # #         while lo > 0 and self.floor[lo-1][c] != "#": lo -= 1
# # # #         while hi < N-1 and self.floor[hi+1][c] != "#": hi += 1
# # # #         return "col", c, lo, hi

# # # #     def move(self, dr, dc):
# # # #         if self.busy or self.won:
# # # #             return
# # # #         r, c = self.player
# # # #         nr, nc = r+dr, c+dc
# # # #         if not (0 <= nr < N and 0 <= nc < N) or self.floor[nr][nc] == "#":
# # # #             self.message = "WALL BLOCKED THAT MOVE. TRY ANOTHER LANE."
# # # #             self.message_color = PINK
# # # #             self.draw_board()
# # # #             self.root.after(550, self.clear_status)
# # # #             return
# # # #         self.busy = True
# # # #         self.last_move_delta = (dr, dc)
# # # #         self.last_shift_direction = -dc if dc else -dr
# # # #         self.moves += 1
# # # #         self.message = "ROOM SHIFT INCOMING..."
# # # #         self.message_color = BLUE
# # # #         self.player_motion = {"from": (r, c), "to": (nr, nc), "progress": 0.0}
# # # #         self.draw_board()
# # # #         self.animate_player(0)

# # # #     def animate_player(self, frame):
# # # #         steps = 5
# # # #         if frame <= steps:
# # # #             self.player_motion["progress"] = frame / steps
# # # #             self.draw_board()
# # # #             self.root.after(12, lambda: self.animate_player(frame+1))
# # # #             return
# # # #         self.player = self.player_motion["to"]
# # # #         self.player_motion = None
# # # #         self.begin_shift()

# # # #     def begin_shift(self):
# # # #         r, c = self.player
# # # #         # Direction opposite the player's step, within the open corridor segment.
# # # #         # The previous position is recoverable from the final movement destination.
# # # #         # Store last direction from the animated move before clearing it.
# # # #         # Direction is assigned by move() below.
# # # #         direction = self.last_shift_direction
# # # #         axis, fixed, lo, hi = self.find_segment(r, c, *self.last_move_delta)
# # # #         old_tiles = [row[:] for row in self.tiles]
# # # #         line = self.tiles[r][lo:hi+1] if axis == "row" else [self.tiles[i][c] for i in range(lo, hi+1)]
# # # #         old_exit = self.exit
# # # #         new_line = line[-direction:] + line[:-direction]
# # # #         # direction is +1 for right/down and -1 for left/up; list rotation follows it.
# # # #         if axis == "row":
# # # #             self.tiles[r][lo:hi+1] = new_line
# # # #         else:
# # # #             for i, value in enumerate(new_line): self.tiles[lo+i][c] = value
# # # #         er, ec = self.exit
# # # #         if axis == "row" and er == r and lo <= ec <= hi:
# # # #             ec = lo + ((ec-lo+direction) % (hi-lo+1))
# # # #         elif axis == "col" and ec == c and lo <= er <= hi:
# # # #             er = lo + ((er-lo+direction) % (hi-lo+1))
# # # #         self.exit = (er, ec)
# # # #         self.animation = {"kind": "shift", "axis": axis, "fixed": fixed,
# # # #                           "lo": lo, "hi": hi, "direction": direction,
# # # #                           "progress": 0.0, "old_exit": old_exit,
# # # #                           "old_tiles": old_tiles}
# # # #         self.draw_board()
# # # #         self.animate_shift(0)

# # # #     def animate_shift(self, frame):
# # # #         steps = 7
# # # #         if frame <= steps:
# # # #             t = frame / steps
# # # #             self.animation["progress"] = t*t*(3-2*t)
# # # #             self.draw_board()
# # # #             self.root.after(14, lambda: self.animate_shift(frame+1))
# # # #             return
# # # #         self.animation = None
# # # #         self.busy = False
# # # #         if self.player == self.exit:
# # # #             self.won = True
# # # #             self.completed.add(self.level_index)
# # # #             self.unlocked = min(len(LEVELS)-1, max(self.unlocked, self.level_index+1))
# # # #             self.message = "EXIT CAUGHT! NICE SHIFT."
# # # #             self.message_color = TEAL
# # # #             if self.level_index + 1 < len(LEVELS):
# # # #                 self.next_button.config(state="normal", text="NEXT LEVEL  [ENTER]")
# # # #             else:
# # # #                 self.next_button.config(state="disabled", text="ALL STAGES CLEARED")
# # # #         else:
# # # #             self.message = "CORRIDOR SHIFTED. WHERE WILL THE EXIT GO NEXT?"
# # # #             self.message_color = BLUE
# # # #         self.draw_board()

# # # #     def clear_status(self):
# # # #         if not self.busy and self.level_index not in self.completed:
# # # #             self.message = LEVELS[self.level_index]["hint"].upper()
# # # #             self.message_color = TEAL
# # # #             self.draw_board()

# # # #     def reset_level(self):
# # # #         self.load_level(self.level_index)
# # # #         self.message = "STAGE RESET. TRY A NEW ROUTE."
# # # #         self.message_color = TEAL
# # # #         self.next_button.config(state="disabled", text="NEXT LEVEL  [ENTER]")
# # # #         self.draw_board()

# # # #     def next_level(self):
# # # #         if self.level_index in self.completed and self.level_index+1 < len(LEVELS):
# # # #             self.load_level(self.level_index+1)
# # # #             self.message = "NEW STAGE LOADED. YOU'VE GOT THIS."
# # # #             self.message_color = TEAL
# # # #             self.next_button.config(state="disabled", text="NEXT LEVEL  [ENTER]")
# # # #             self.draw_board()

# # # #     def animate_idle(self):
# # # #         self.pulse += 0.19
# # # #         rings = self.canvas.find_withtag("exit_pulse")
# # # #         if rings:
# # # #             coords = self.canvas.coords(rings[0])
# # # #             if len(coords) == 4:
# # # #                 cx = (coords[0] + coords[2]) / 2
# # # #                 cy = (coords[1] + coords[3]) / 2
# # # #                 radius = 28 + 2 * (0.5 + 0.5 * math.sin(self.pulse))
# # # #                 self.canvas.coords(rings[0], cx-radius, cy-radius,
# # # #                                    cx+radius, cy+radius)
# # # #         self.root.after(90, self.animate_idle)

# # # # if __name__ == "__main__":
# # # #     root = tk.Tk()
# # # #     game = ShiftRoom(root)
# # # #     root.mainloop()

# # # # ------------------------------------------------------------------------------------------

# # # import math
# # # import tkinter as tk

# # # # SHIFT//ROOM — neon corridor puzzler, built with Python's standard library.

# # # LEVELS = [
# # #     {
# # #         "name": "BOOT SEQUENCE", "hint": "Two right steps. Watch the exit slide toward you.",
# # #         "map": ["....."] * 5, "start": (2, 0), "exit": (2, 4), "par": 2,
# # #     },
# # #     {
# # #         "name": "SPLIT DECISION", "hint": "Walls split corridors. Turn around the middle block.",
# # #         "map": ["#....", "..#.#", ".....", "#.#..", ".#..."],
# # #         "start": (2, 4), "exit": (2, 1), "par": 4,
# # #     },
# # #     {
# # #         "name": "CROSS CURRENT", "hint": "Use the vertical lane to pull the exit into reach.",
# # #         "map": [".#...", ".....", "#.#.#", "#.#..", "....."],
# # #         "start": (2, 3), "exit": (3, 4), "par": 7,
# # #     },
# # #     {
# # #         "name": "THE DETOUR", "hint": "A short corridor can sling the exit around a corner.",
# # #         "map": [".....", ".....", ".#.#.", "..#..", "...##"],
# # #         "start": (3, 1), "exit": (3, 4), "par": 8,
# # #     },
# # #     {
# # #         "name": "ECHO CHAMBER", "hint": "Plan two turns ahead. Every move shifts a whole lane.",
# # #         "map": [".....", ".....", "##...", "..#..", "....."],
# # #         "start": (2, 4), "exit": (3, 1), "par": 11,
# # #     },
# # #     {
# # #         "name": "NARROW SIGNAL", "hint": "Read the gaps. The exit can move through crossings.",
# # #         "map": ["#....", "#.#..", "..###", ".#...", "....."],
# # #         "start": (4, 2), "exit": (0, 4), "par": 13,
# # #     },
# # #     {
# # #         "name": "OFFSET ENGINE", "hint": "Several lanes interact. Watch where the portal will land.",
# # #         "map": ["...##", "..#..", ".#..#", "..#..", "#...."],
# # #         "start": (3, 3), "exit": (1, 1), "par": 14,
# # #     },
# # #     {
# # #         "name": "FINAL FLUX", "hint": "The whole board is in play. Think, shift, repeat.",
# # #         "map": ["#....", "..#..", ".#...", ".....", ".#..."],
# # #         "start": (3, 3), "exit": (1, 1), "par": 16,
# # #     },
# # #     {
# # #         "name": "SLOW BURN", "hint": "Long route, narrow timing. Let the corridor do the work.",
# # #         "map": [".....", ".....", "...#.", "..#..", "....#"],
# # #         "start": (1, 0), "exit": (3, 3), "par": 17,
# # #     },
# # #     {
# # #         "name": "DEAD END LOOP", "hint": "Read the wall pattern before committing to a lane.",
# # #         "map": ["....#", "..#..", ".#.#.", "..#..", "#...."],
# # #         "start": (0, 3), "exit": (1, 1), "par": 17,
# # #     },
# # #     {
# # #         "name": "CHAIN REACTION", "hint": "Cross between lanes to redirect the moving exit.",
# # #         "map": [".....", "...#.", ".##..", "....#", "...#."],
# # #         "start": (4, 1), "exit": (2, 3), "par": 18,
# # #     },
# # #     {
# # #         "name": "LASER VAULT", "hint": "The center is pinched shut. Route around the outside.",
# # #         "map": ["#..#.", "....#", ".##..", "..#.#", "....."],
# # #         "start": (4, 4), "exit": (0, 2), "par": 18,
# # #     },
# # #     {
# # #         "name": "SHIFT LOCK", "hint": "The exit is close on the map. The route is the trick.",
# # #         "map": ["....#", "..#..", "...#.", ".#.#.", "#...."],
# # #         "start": (1, 1), "exit": (1, 4), "par": 19,
# # #     },
# # #     {
# # #         "name": "GLASS MAZE", "hint": "Follow the openings, then use their shifts to close the gap.",
# # #         "map": ["#..#.", "#....", ".#.#.", ".....", "#.#.#"],
# # #         "start": (3, 1), "exit": (0, 1), "par": 19,
# # #     },
# # #     {
# # #         "name": "NINE LIVES", "hint": "A tight network. Every turn changes the next choice.",
# # #         "map": ["#....", "#.#..", ".#..#", ".#..#", "...#."],
# # #         "start": (2, 0), "exit": (0, 4), "par": 20,
# # #     },
# # #     {
# # #         "name": "BLACKOUT", "hint": "Keep track of both your position and the exit's lane.",
# # #         "map": ["...#.", ".##.#", "...##", "#....", ".##.."],
# # #         "start": (0, 2), "exit": (4, 3), "par": 20,
# # #     },
# # #     {
# # #         "name": "HOLLOW GRID", "hint": "The crossings are sparse. Each one matters.",
# # #         "map": ["..#..", ".....", "...#.", ".##..", "....#"],
# # #         "start": (3, 4), "exit": (4, 3), "par": 21,
# # #     },
# # #     {
# # #         "name": "SIGNAL HUNT", "hint": "Thread the long corridors without losing the exit.",
# # #         "map": ["....#", "..#..", "#....", "..##.", ".#..."],
# # #         "start": (4, 3), "exit": (1, 0), "par": 21,
# # #     },
# # #     {
# # #         "name": "VIOLET CIRCUIT", "hint": "Plan around the blocked corners and shifting center lanes.",
# # #         "map": [".#...", "....#", ".#...", "..##.", "#...."],
# # #         "start": (3, 0), "exit": (4, 1), "par": 22,
# # #     },
# # #     {
# # #         "name": "SPLIT SECTOR", "hint": "The exit starts far away. Build a route across the grid.",
# # #         "map": ["..#.#", "....#", "#.#..", "....#", ".#..."],
# # #         "start": (4, 4), "exit": (0, 0), "par": 22,
# # #     },
# # #     {
# # #         "name": "DEEP CURRENT", "hint": "Long shifts, tight turns. Keep the whole board in mind.",
# # #         "map": [".....", ".##..", ".##..", "..#..", "#...."],
# # #         "start": (3, 0), "exit": (3, 1), "par": 23,
# # #     },
# # #     {
# # #         "name": "HARD RESET", "hint": "One of the longest routes. Look for the hidden crossing.",
# # #         "map": ["....#", ".##..", ".###.", ".....", "....."],
# # #         "start": (0, 1), "exit": (1, 3), "par": 23,
# # #     },
# # #     {
# # #         "name": "ENDLESS FLUX", "hint": "Expert route. Let each corridor shift set up the next.",
# # #         "map": ["#....", "..##.", ".###.", ".....", "..#.."],
# # #         "start": (0, 2), "exit": (1, 1), "par": 24,
# # #     },
# # #     {
# # #         "name": "ENDLESS FLUX // MIRROR", "hint": "The final board, reflected. Expect a familiar shape to behave differently.",
# # #         "map": ["....#", ".##..", ".###.", ".....", "..#.."],
# # #         "start": (0, 2), "exit": (1, 3), "par": 24,
# # #     },
# # # ]

# # # N = 5
# # # CELL = 92
# # # GAP = 9
# # # PAD = 18
# # # BOARD_SIZE = PAD * 2 + N * CELL + (N - 1) * GAP
# # # BG = "#090d16"
# # # PANEL = "#111a29"
# # # PANEL_2 = "#172337"
# # # TEXT = "#edf4ff"
# # # MUTED = "#91a1ba"
# # # TEAL = "#65f7d1"
# # # PINK = "#ff68c8"
# # # PURPLE = "#a58bff"
# # # BLUE = "#65b8ff"
# # # ROOM_COLORS = ["#173047", "#1b3540", "#252c49", "#203a36"]

# # # class ShiftRoom:
# # #     def __init__(self, root):
# # #         self.root = root
# # #         root.title("SHIFT//ROOM  |  A corridor-shifting puzzle")
# # #         root.configure(bg=BG)
# # #         root.resizable(False, False)
# # #         self.level_index = 0
# # #         self.level_page = 0
# # #         self.unlocked = 0
# # #         self.completed = set()
# # #         self.busy = False
# # #         self.animation = None
# # #         self.player_motion = None
# # #         self.moves = 0
# # #         self.won = False
# # #         self.pulse = 0
# # #         self.message = "READY WHEN YOU ARE."
# # #         self.message_color = TEAL
# # #         self.load_level(0)
# # #         self.build_ui()
# # #         self.draw_board()
# # #         self.root.bind("<Up>", lambda _e: self.move(-1, 0))
# # #         self.root.bind("<Down>", lambda _e: self.move(1, 0))
# # #         self.root.bind("<Left>", lambda _e: self.move(0, -1))
# # #         self.root.bind("<Right>", lambda _e: self.move(0, 1))
# # #         self.root.bind("<w>", lambda _e: self.move(-1, 0))
# # #         self.root.bind("<s>", lambda _e: self.move(1, 0))
# # #         self.root.bind("<a>", lambda _e: self.move(0, -1))
# # #         self.root.bind("<d>", lambda _e: self.move(0, 1))
# # #         self.root.bind("<r>", lambda _e: self.reset_level())
# # #         self.root.bind("<Return>", lambda _e: self.next_level())
# # #         self.animate_idle()

# # #     def load_level(self, index):
# # #         self.level_index = index
# # #         spec = LEVELS[index]
# # #         self.floor = [list(row) for row in spec["map"]]
# # #         self.tiles = [[(r * 3 + c * 2 + index) % len(ROOM_COLORS)
# # #                        for c in range(N)] for r in range(N)]
# # #         self.player = spec["start"]
# # #         self.exit = spec["exit"]
# # #         self.moves = 0
# # #         self.won = False
# # #         self.busy = False
# # #         self.animation = None
# # #         self.player_motion = None
# # #         self.message = spec["hint"].upper()
# # #         self.message_color = TEAL

# # #     def build_ui(self):
# # #         outer = tk.Frame(self.root, bg=BG, padx=24, pady=18)
# # #         outer.pack()
# # #         header = tk.Frame(outer, bg=BG)
# # #         header.pack(fill="x", pady=(0, 15))
# # #         title = tk.Frame(header, bg=BG)
# # #         title.pack(side="left")
# # #         tk.Label(title, text="SHIFT", bg=BG, fg=TEXT,
# # #                  font=("Consolas", 27, "bold")).pack(side="left")
# # #         tk.Label(title, text="//ROOM", bg=BG, fg=TEAL,
# # #                  font=("Consolas", 27, "bold")).pack(side="left")
# # #         tk.Label(header, text="A CORRIDOR-SHIFTING PUZZLE", bg=BG, fg=MUTED,
# # #                  font=("Consolas", 10, "bold")).pack(side="right", pady=(16, 0))

# # #         body = tk.Frame(outer, bg=BG)
# # #         body.pack()
# # #         self.canvas = tk.Canvas(body, width=BOARD_SIZE, height=BOARD_SIZE,
# # #                                 bg=BG, highlightthickness=0)
# # #         self.canvas.pack(side="left", padx=(0, 20))
# # #         self.panel = tk.Frame(body, bg=BG, width=310)
# # #         self.panel.pack(side="left", fill="y")
# # #         self.panel.pack_propagate(False)

# # #         self.stage_label = tk.Label(self.panel, text="", bg=BG, fg=TEAL,
# # #                                     font=("Consolas", 10, "bold"), anchor="w")
# # #         self.stage_label.pack(fill="x", pady=(2, 5))
# # #         self.level_title = tk.Label(self.panel, text="", bg=BG, fg=TEXT,
# # #                                     font=("Consolas", 20, "bold"), anchor="w", wraplength=300)
# # #         self.level_title.pack(fill="x")

# # #         stat = tk.Frame(self.panel, bg=PANEL, padx=14, pady=12)
# # #         stat.pack(fill="x", pady=(15, 12))
# # #         tk.Label(stat, text="MOVES / PAR", bg=PANEL, fg=MUTED,
# # #                  font=("Consolas", 9, "bold")).pack(side="left")
# # #         self.moves_label = tk.Label(stat, text="00", bg=PANEL, fg=TEAL,
# # #                                     font=("Consolas", 21, "bold"))
# # #         self.moves_label.pack(side="right")

# # #         tk.Label(self.panel, text="HOW TO PLAY", bg=BG, fg=PURPLE,
# # #                  font=("Consolas", 10, "bold"), anchor="w").pack(fill="x", pady=(5, 7))
# # #         rules = ("Move into an open room. That corridor slides one room\n"
# # #                  "back the other way. Walls split corridors and stay put.\n\n"
# # #                  "Catch the glowing exit as the rooms shift.")
# # #         tk.Label(self.panel, text=rules, bg=BG, fg=TEXT, justify="left",
# # #                  font=("Segoe UI", 10), anchor="w", wraplength=300).pack(fill="x")

# # #         tk.Label(self.panel, text="LEVEL SELECT", bg=BG, fg=PURPLE,
# # #                  font=("Consolas", 10, "bold"), anchor="w").pack(fill="x", pady=(20, 8))
# # #         self.level_canvas = tk.Canvas(self.panel, width=306, height=134,
# # #                                       bg=BG, highlightthickness=0)
# # #         self.level_canvas.pack(fill="x")
# # #         self.level_canvas.bind("<Button-1>", self.pick_level)

# # #         self.hint_box = tk.Frame(self.panel, bg=PANEL, padx=13, pady=11)
# # #         self.hint_box.pack(fill="x", pady=(12, 0))
# # #         tk.Label(self.hint_box, text="CURRENT TRANSMISSION", bg=PANEL,
# # #                  fg=MUTED, font=("Consolas", 8, "bold"), anchor="w").pack(fill="x")
# # #         self.hint_label = tk.Label(self.hint_box, text="", bg=PANEL, fg=TEXT,
# # #                                    font=("Segoe UI", 10), justify="left", anchor="w",
# # #                                    wraplength=280, height=2)
# # #         self.hint_label.pack(fill="x", pady=(5, 0))

# # #         bottom = tk.Frame(self.panel, bg=BG)
# # #         bottom.pack(fill="x", side="bottom", pady=(12, 0))
# # #         self.action_button = tk.Button(bottom, text="RESTART   [R]", command=self.reset_level,
# # #             bg=PANEL_2, fg=TEXT, activebackground="#263957", activeforeground=TEXT,
# # #             relief="flat", padx=12, pady=9, font=("Consolas", 9, "bold"), cursor="hand2")
# # #         self.action_button.pack(side="left", fill="x", expand=True, padx=(0, 6))
# # #         self.next_button = tk.Button(bottom, text="NEXT LEVEL  [ENTER]", command=self.next_level,
# # #             bg="#164438", fg=TEAL, activebackground="#205946", activeforeground=TEXT,
# # #             relief="flat", padx=10, pady=9, font=("Consolas", 9, "bold"), cursor="hand2",
# # #             state="disabled")
# # #         self.next_button.pack(side="left", fill="x", expand=True)

# # #         self.status_label = tk.Label(outer, text="", bg=BG, fg=TEAL,
# # #                                      font=("Consolas", 9, "bold"), anchor="w")
# # #         self.status_label.pack(fill="x", pady=(10, 0))

# # #     def cell_xy(self, r, c):
# # #         return PAD + c * (CELL + GAP), PAD + r * (CELL + GAP)

# # #     def draw_tile(self, r, c, tile_id, shift=None):
# # #         x, y = self.cell_xy(r, c)
# # #         if shift:
# # #             axis, fixed, lo, hi, direction, progress = (shift[k] for k in
# # #                 ("axis", "fixed", "lo", "hi", "direction", "progress"))
# # #             moving = (r == fixed) if axis == "row" else (c == fixed)
# # #             index = c if axis == "row" else r
# # #             if moving and lo <= index <= hi:
# # #                 raw = index + direction * progress
# # #                 length = hi - lo + 1
# # #                 positions = [raw]
# # #                 if raw < lo:
# # #                     positions.append(raw + length)
# # #                 elif raw > hi:
# # #                     positions.append(raw - length)
# # #                 for pos in positions:
# # #                     if axis == "row":
# # #                         px = x + (pos - c) * (CELL + GAP)
# # #                         py = y
# # #                     else:
# # #                         px = x
# # #                         py = y + (pos - r) * (CELL + GAP)
# # #                     if lo - 0.9 <= pos <= hi + 0.9:
# # #                         self.draw_room(px, py, tile_id)
# # #                 return
# # #         self.draw_room(x, y, tile_id)

# # #     def draw_room(self, x, y, tile_id):
# # #         self.canvas.create_rectangle(x, y, x + CELL, y + CELL,
# # #             fill=ROOM_COLORS[tile_id], outline="#2e4963", width=1)
# # #         self.draw_glyph(x, y, tile_id)

# # #     def draw_glyph(self, x, y, tile_id):
# # #         # Thin traces, nodes and a moving color tile give the board a sci-fi console look.
# # #         accent = ["#4a9ac0", "#42aa9b", "#8270c5", "#59a982"][tile_id]
# # #         cx, cy = x + CELL/2, y + CELL/2
# # #         self.canvas.create_oval(cx-19, cy-19, cx+19, cy+19,
# # #                                 outline=accent, width=2)
# # #         self.canvas.create_oval(cx-4, cy-4, cx+4, cy+4,
# # #                                 fill=accent, outline="")
# # #         self.canvas.create_line(cx-30, cy, cx-21, cy, fill=accent, width=2)
# # #         self.canvas.create_line(cx+21, cy, cx+30, cy, fill=accent, width=2)
# # #         self.canvas.create_line(cx, cy-30, cx, cy-21, fill=accent, width=2)
# # #         self.canvas.create_line(cx, cy+21, cx, cy+30, fill=accent, width=2)
# # #         self.canvas.create_text(x+11, y+10, text=f"{tile_id+1:02}", anchor="nw",
# # #                                 fill="#7590aa", font=("Consolas", 7, "bold"))

# # #     def draw_board(self):
# # #         self.canvas.delete("all")
# # #         self.canvas.create_rectangle(4, 4, BOARD_SIZE-4, BOARD_SIZE-4,
# # #                                      fill="#0b1220", outline="#1c2b40", width=2)
# # #         shift = self.animation if self.animation and self.animation["kind"] == "shift" else None
# # #         for r in range(N):
# # #             for c in range(N):
# # #                 x, y = self.cell_xy(r, c)
# # #                 if self.floor[r][c] == "#":
# # #                     self.canvas.create_rectangle(x, y, x+CELL, y+CELL,
# # #                         fill="#101725", outline="#27334a", width=2)
# # #                     self.canvas.create_line(x+24, y+24, x+CELL-24, y+CELL-24,
# # #                                             fill="#344057", width=3)
# # #                     self.canvas.create_line(x+CELL-24, y+24, x+24, y+CELL-24,
# # #                                             fill="#344057", width=3)
# # #                     self.canvas.create_oval(x+CELL/2-3, y+CELL/2-3,
# # #                                             x+CELL/2+3, y+CELL/2+3,
# # #                                             fill="#58647b", outline="")
# # #                 else:
# # #                     self.canvas.create_rectangle(x, y, x+CELL, y+CELL,
# # #                         fill="#111b2a", outline="#1e3044", width=1)
# # #                     tile_id = self.tiles[r][c]
# # #                     if shift:
# # #                         if shift["axis"] == "row" and r == shift["fixed"] and shift["lo"] <= c <= shift["hi"]:
# # #                             tile_id = shift["old_tiles"][r][c]
# # #                         elif shift["axis"] == "col" and c == shift["fixed"] and shift["lo"] <= r <= shift["hi"]:
# # #                             tile_id = shift["old_tiles"][r][c]
# # #                     self.draw_tile(r, c, tile_id, shift)

# # #         # Keep blockers visually fixed above any room tiles sliding past them.
# # #         for r in range(N):
# # #             for c in range(N):
# # #                 if self.floor[r][c] == "#":
# # #                     x, y = self.cell_xy(r, c)
# # #                     self.canvas.create_rectangle(x, y, x+CELL, y+CELL,
# # #                         fill="#101725", outline="#27334a", width=2)
# # #                     self.canvas.create_line(x+24, y+24, x+CELL-24, y+CELL-24,
# # #                                             fill="#344057", width=3)
# # #                     self.canvas.create_line(x+CELL-24, y+24, x+24, y+CELL-24,
# # #                                             fill="#344057", width=3)
# # #                     self.canvas.create_oval(x+CELL/2-3, y+CELL/2-3,
# # #                                             x+CELL/2+3, y+CELL/2+3,
# # #                                             fill="#58647b", outline="")

# # #         # The start beacon stays where this run began.
# # #         sr, sc = LEVELS[self.level_index]["start"]
# # #         sx, sy = self.cell_xy(sr, sc)
# # #         self.canvas.create_text(sx+10, sy+CELL-10, text="IN",
# # #             anchor="sw", fill="#d3a9ff", font=("Consolas", 8, "bold"))

# # #         er, ec = self.exit
# # #         if shift:
# # #             axis, fixed, lo, hi, direction, progress = (shift[k] for k in
# # #                 ("axis", "fixed", "lo", "hi", "direction", "progress"))
# # #             er, ec = shift["old_exit"]
# # #             moving = (er == fixed) if axis == "row" else (ec == fixed)
# # #             along = ec if axis == "row" else er
# # #             if moving and lo <= along <= hi:
# # #                 along_pos = along + direction * progress
# # #                 length = hi - lo + 1
# # #                 if along_pos < lo:
# # #                     along_pos += length
# # #                 elif along_pos > hi:
# # #                     along_pos -= length
# # #                 if axis == "row": er, ec = er, along_pos
# # #                 else: er, ec = along_pos, ec
# # #         ex, ey = self.cell_xy(er, ec)
# # #         pulse = 2 + 2 * (0.5 + 0.5 * math.sin(self.pulse))
# # #         self.canvas.create_oval(ex+20-pulse, ey+20-pulse, ex+CELL-20+pulse,
# # #                                 ey+CELL-20+pulse, outline="#7548ad", width=3,
# # #                                 tags=("exit_pulse",))
# # #         self.canvas.create_oval(ex+27, ey+27, ex+CELL-27, ey+CELL-27,
# # #                                 fill="#281e48", outline=PURPLE, width=3)
# # #         self.canvas.create_oval(ex+37, ey+37, ex+CELL-37, ey+CELL-37,
# # #                                 fill=PINK, outline="#ffe3f5", width=2)
# # #         self.canvas.create_text(ex+CELL/2, ey+12, text="EXIT", fill="#f3d9ff",
# # #                                 font=("Consolas", 7, "bold"))

# # #         pr, pc = self.player
# # #         if self.player_motion:
# # #             m = self.player_motion
# # #             t = m["progress"]
# # #             t = t*t*(3-2*t)
# # #             pr = m["from"][0] + (m["to"][0]-m["from"][0]) * t
# # #             pc = m["from"][1] + (m["to"][1]-m["from"][1]) * t
# # #         px = PAD + pc*(CELL+GAP) + CELL/2
# # #         py = PAD + pr*(CELL+GAP) + CELL/2
# # #         glow = 4 + 2 * (0.5 + 0.5 * math.sin(self.pulse + 1.2))
# # #         self.canvas.create_oval(px-20-glow, py-20-glow, px+20+glow, py+20+glow,
# # #                                 fill="#18493f", outline="#327d6b", width=2)
# # #         self.canvas.create_oval(px-17, py-17, px+17, py+17,
# # #                                 fill=TEAL, outline="#d6fff4", width=2)
# # #         self.canvas.create_oval(px-5, py-5, px+5, py+5,
# # #                                 fill="#effffb", outline="")

# # #         spec = LEVELS[self.level_index]
# # #         self.stage_label.config(text=f"STAGE {self.level_index+1:02}  /  {len(LEVELS):02}")
# # #         self.level_title.config(text=spec["name"])
# # #         self.moves_label.config(text=f"{self.moves:02} / {spec['par']:02}")
# # #         self.hint_label.config(text=spec["hint"])
# # #         self.status_label.config(text=self.message, fg=self.message_color)
# # #         self.draw_level_select()

# # #     def draw_level_select(self):
# # #         c = self.level_canvas
# # #         c.delete("all")
# # #         for slot in range(8):
# # #             i = self.level_page * 8 + slot
# # #             col, row = slot % 4, slot // 4
# # #             x, y = 2 + col*75, 2 + row*49
# # #             unlocked = i < len(LEVELS) and i <= self.unlocked
# # #             selected = i == self.level_index
# # #             completed = i in self.completed
# # #             fill = "#1d3b3a" if selected else (PANEL_2 if unlocked else "#111723")
# # #             outline = TEAL if selected else ("#34506b" if unlocked else "#202a39")
# # #             c.create_rectangle(x, y, x+68, y+40, fill=fill, outline=outline, width=2)
# # #             label = ("✓" if completed else (f"{i+1:02}" if unlocked else "· ·")) if i < len(LEVELS) else ""
# # #             c.create_text(x+34, y+20, text=label,
# # #                 fill=TEAL if completed or selected else (TEXT if unlocked else "#59667a"),
# # #                 font=("Consolas", 12, "bold"))
# # #         pages = (len(LEVELS) + 7) // 8
# # #         c.create_rectangle(4, 103, 104, 130, fill=PANEL_2,
# # #                            outline="#34506b", width=1)
# # #         c.create_text(54, 116, text="‹  PREV", fill=TEXT if self.level_page else "#59667a",
# # #                       font=("Consolas", 8, "bold"))
# # #         c.create_text(153, 116, text=f"PAGE {self.level_page+1} / {pages}",
# # #                       fill=MUTED, font=("Consolas", 8, "bold"))
# # #         c.create_rectangle(202, 103, 302, 130, fill=PANEL_2,
# # #                            outline="#34506b", width=1)
# # #         c.create_text(252, 116, text="NEXT  ›", fill=TEXT if self.level_page+1 < pages else "#59667a",
# # #                       font=("Consolas", 8, "bold"))

# # #     def pick_level(self, event):
# # #         pages = (len(LEVELS) + 7) // 8
# # #         if event.y >= 100:
# # #             if event.x < 150 and self.level_page > 0:
# # #                 self.level_page -= 1
# # #             elif event.x >= 200 and self.level_page + 1 < pages:
# # #                 self.level_page += 1
# # #             self.draw_level_select()
# # #             return
# # #         col = max(0, min(3, (event.x-2)//75))
# # #         row = max(0, min(1, (event.y-2)//49))
# # #         index = self.level_page * 8 + int(row*4+col)
# # #         if index <= self.unlocked and index < len(LEVELS) and not self.busy:
# # #             self.load_level(index)
# # #             self.message = "STAGE LOADED. FIND THE EXIT."
# # #             self.message_color = TEAL
# # #             self.next_button.config(state="disabled", text="NEXT LEVEL  [ENTER]")
# # #             self.draw_board()

# # #     def find_segment(self, r, c, dr, dc):
# # #         if dc:
# # #             lo = hi = c
# # #             while lo > 0 and self.floor[r][lo-1] != "#": lo -= 1
# # #             while hi < N-1 and self.floor[r][hi+1] != "#": hi += 1
# # #             return "row", r, lo, hi
# # #         lo = hi = r
# # #         while lo > 0 and self.floor[lo-1][c] != "#": lo -= 1
# # #         while hi < N-1 and self.floor[hi+1][c] != "#": hi += 1
# # #         return "col", c, lo, hi

# # #     def move(self, dr, dc):
# # #         if self.busy or self.won:
# # #             return
# # #         r, c = self.player
# # #         nr, nc = r+dr, c+dc
# # #         if not (0 <= nr < N and 0 <= nc < N) or self.floor[nr][nc] == "#":
# # #             self.message = "WALL BLOCKED THAT MOVE. TRY ANOTHER LANE."
# # #             self.message_color = PINK
# # #             self.draw_board()
# # #             self.root.after(550, self.clear_status)
# # #             return
# # #         self.busy = True
# # #         self.last_move_delta = (dr, dc)
# # #         self.last_shift_direction = -dc if dc else -dr
# # #         self.moves += 1
# # #         self.message = "ROOM SHIFT INCOMING..."
# # #         self.message_color = BLUE
# # #         self.player_motion = {"from": (r, c), "to": (nr, nc), "progress": 0.0}
# # #         self.draw_board()
# # #         self.animate_player(0)

# # #     def animate_player(self, frame):
# # #         steps = 5
# # #         if frame <= steps:
# # #             self.player_motion["progress"] = frame / steps
# # #             self.draw_board()
# # #             self.root.after(12, lambda: self.animate_player(frame+1))
# # #             return
# # #         self.player = self.player_motion["to"]
# # #         self.player_motion = None
# # #         self.begin_shift()

# # #     def begin_shift(self):
# # #         r, c = self.player
# # #         # Direction opposite the player's step, within the open corridor segment.
# # #         # The previous position is recoverable from the final movement destination.
# # #         # Store last direction from the animated move before clearing it.
# # #         # Direction is assigned by move() below.
# # #         direction = self.last_shift_direction
# # #         axis, fixed, lo, hi = self.find_segment(r, c, *self.last_move_delta)
# # #         old_tiles = [row[:] for row in self.tiles]
# # #         line = self.tiles[r][lo:hi+1] if axis == "row" else [self.tiles[i][c] for i in range(lo, hi+1)]
# # #         old_exit = self.exit
# # #         new_line = line[-direction:] + line[:-direction]
# # #         # direction is +1 for right/down and -1 for left/up; list rotation follows it.
# # #         if axis == "row":
# # #             self.tiles[r][lo:hi+1] = new_line
# # #         else:
# # #             for i, value in enumerate(new_line): self.tiles[lo+i][c] = value
# # #         er, ec = self.exit
# # #         if axis == "row" and er == r and lo <= ec <= hi:
# # #             ec = lo + ((ec-lo+direction) % (hi-lo+1))
# # #         elif axis == "col" and ec == c and lo <= er <= hi:
# # #             er = lo + ((er-lo+direction) % (hi-lo+1))
# # #         self.exit = (er, ec)
# # #         self.animation = {"kind": "shift", "axis": axis, "fixed": fixed,
# # #                           "lo": lo, "hi": hi, "direction": direction,
# # #                           "progress": 0.0, "old_exit": old_exit,
# # #                           "old_tiles": old_tiles}
# # #         self.draw_board()
# # #         self.animate_shift(0)

# # #     def animate_shift(self, frame):
# # #         steps = 7
# # #         if frame <= steps:
# # #             t = frame / steps
# # #             self.animation["progress"] = t*t*(3-2*t)
# # #             self.draw_board()
# # #             self.root.after(14, lambda: self.animate_shift(frame+1))
# # #             return
# # #         self.animation = None
# # #         self.busy = False
# # #         if self.player == self.exit:
# # #             self.won = True
# # #             self.completed.add(self.level_index)
# # #             self.unlocked = min(len(LEVELS)-1, max(self.unlocked, self.level_index+1))
# # #             self.message = "EXIT CAUGHT! NICE SHIFT."
# # #             self.message_color = TEAL
# # #             if self.level_index + 1 < len(LEVELS):
# # #                 self.next_button.config(state="normal", text="NEXT LEVEL  [ENTER]")
# # #             else:
# # #                 self.next_button.config(state="disabled", text="ALL STAGES CLEARED")
# # #         else:
# # #             self.message = "CORRIDOR SHIFTED. WHERE WILL THE EXIT GO NEXT?"
# # #             self.message_color = BLUE
# # #         self.draw_board()

# # #     def clear_status(self):
# # #         if not self.busy and self.level_index not in self.completed:
# # #             self.message = LEVELS[self.level_index]["hint"].upper()
# # #             self.message_color = TEAL
# # #             self.draw_board()

# # #     def reset_level(self):
# # #         self.load_level(self.level_index)
# # #         self.message = "STAGE RESET. TRY A NEW ROUTE."
# # #         self.message_color = TEAL
# # #         self.next_button.config(state="disabled", text="NEXT LEVEL  [ENTER]")
# # #         self.draw_board()

# # #     def next_level(self):
# # #         if self.level_index in self.completed and self.level_index+1 < len(LEVELS):
# # #             self.load_level(self.level_index+1)
# # #             self.level_page = self.level_index // 8
# # #             self.message = "NEW STAGE LOADED. YOU'VE GOT THIS."
# # #             self.message_color = TEAL
# # #             self.next_button.config(state="disabled", text="NEXT LEVEL  [ENTER]")
# # #             self.draw_board()

# # #     def animate_idle(self):
# # #         self.pulse += 0.19
# # #         rings = self.canvas.find_withtag("exit_pulse")
# # #         if rings:
# # #             coords = self.canvas.coords(rings[0])
# # #             if len(coords) == 4:
# # #                 cx = (coords[0] + coords[2]) / 2
# # #                 cy = (coords[1] + coords[3]) / 2
# # #                 radius = 28 + 2 * (0.5 + 0.5 * math.sin(self.pulse))
# # #                 self.canvas.coords(rings[0], cx-radius, cy-radius,
# # #                                    cx+radius, cy+radius)
# # #         self.root.after(90, self.animate_idle)

# # # if __name__ == "__main__":
# # #     root = tk.Tk()
# # #     game = ShiftRoom(root)
# # #     root.mainloop()

# # # ------------------------------------------------------------------------------------------

# # import math
# # import tkinter as tk

# # # SHIFT//ROOM — neon corridor puzzler, built with Python's standard library.

# # LEVELS = [
# #     {
# #         "name": "BOOT SEQUENCE", "hint": "Two right steps. Watch the exit slide toward you.",
# #         "map": ["....."] * 5, "start": (2, 0), "exit": (2, 4), "par": 2,
# #     },
# #     {
# #         "name": "SPLIT DECISION", "hint": "Walls split corridors. Turn around the middle block.",
# #         "map": ["#....", "..#.#", ".....", "#.#..", ".#..."],
# #         "start": (2, 4), "exit": (2, 1), "par": 4,
# #     },
# #     {
# #         "name": "CROSS CURRENT", "hint": "Use the vertical lane to pull the exit into reach.",
# #         "map": [".#...", ".....", "#.#.#", "#.#..", "....."],
# #         "start": (2, 3), "exit": (3, 4), "par": 7,
# #     },
# #     {
# #         "name": "THE DETOUR", "hint": "A short corridor can sling the exit around a corner.",
# #         "map": [".....", ".....", ".#.#.", "..#..", "...##"],
# #         "start": (3, 1), "exit": (3, 4), "par": 8,
# #     },
# #     {
# #         "name": "ECHO CHAMBER", "hint": "Plan two turns ahead. Every move shifts a whole lane.",
# #         "map": [".....", ".....", "##...", "..#..", "....."],
# #         "start": (2, 4), "exit": (3, 1), "par": 11,
# #     },
# #     {
# #         "name": "NARROW SIGNAL", "hint": "Read the gaps. The exit can move through crossings.",
# #         "map": ["#....", "#.#..", "..###", ".#...", "....."],
# #         "start": (4, 2), "exit": (0, 4), "par": 13,
# #     },
# #     {
# #         "name": "OFFSET ENGINE", "hint": "Several lanes interact. Watch where the portal will land.",
# #         "map": ["...##", "..#..", ".#..#", "..#..", "#...."],
# #         "start": (3, 3), "exit": (1, 1), "par": 14,
# #     },
# #     {
# #         "name": "FINAL FLUX", "hint": "The whole board is in play. Think, shift, repeat.",
# #         "map": ["#....", "..#..", ".#...", ".....", ".#..."],
# #         "start": (3, 3), "exit": (1, 1), "par": 16,
# #     },
# #     {
# #         "name": "SLOW BURN", "hint": "Long route, narrow timing. Let the corridor do the work.",
# #         "map": [".....", ".....", "...#.", "..#..", "....#"],
# #         "start": (1, 0), "exit": (3, 3), "par": 17,
# #     },
# #     {
# #         "name": "DEAD END LOOP", "hint": "Read the wall pattern before committing to a lane.",
# #         "map": ["....#", "..#..", ".#.#.", "..#..", "#...."],
# #         "start": (0, 3), "exit": (1, 1), "par": 17,
# #     },
# #     {
# #         "name": "CHAIN REACTION", "hint": "Cross between lanes to redirect the moving exit.",
# #         "map": [".....", "...#.", ".##..", "....#", "...#."],
# #         "start": (4, 1), "exit": (2, 3), "par": 18,
# #     },
# #     {
# #         "name": "LASER VAULT", "hint": "The center is pinched shut. Route around the outside.",
# #         "map": ["#..#.", "....#", ".##..", "..#.#", "....."],
# #         "start": (4, 4), "exit": (0, 2), "par": 18,
# #     },
# #     {
# #         "name": "SHIFT LOCK", "hint": "The exit is close on the map. The route is the trick.",
# #         "map": ["....#", "..#..", "...#.", ".#.#.", "#...."],
# #         "start": (1, 1), "exit": (1, 4), "par": 19,
# #     },
# #     {
# #         "name": "GLASS MAZE", "hint": "Follow the openings, then use their shifts to close the gap.",
# #         "map": ["#..#.", "#....", ".#.#.", ".....", "#.#.#"],
# #         "start": (3, 1), "exit": (0, 1), "par": 19,
# #     },
# #     {
# #         "name": "NINE LIVES", "hint": "A tight network. Every turn changes the next choice.",
# #         "map": ["#....", "#.#..", ".#..#", ".#..#", "...#."],
# #         "start": (2, 0), "exit": (0, 4), "par": 20,
# #     },
# #     {
# #         "name": "BLACKOUT", "hint": "Keep track of both your position and the exit's lane.",
# #         "map": ["...#.", ".##.#", "...##", "#....", ".##.."],
# #         "start": (0, 2), "exit": (4, 3), "par": 20,
# #     },
# #     {
# #         "name": "HOLLOW GRID", "hint": "The crossings are sparse. Each one matters.",
# #         "map": ["..#..", ".....", "...#.", ".##..", "....#"],
# #         "start": (3, 4), "exit": (4, 3), "par": 21,
# #     },
# #     {
# #         "name": "SIGNAL HUNT", "hint": "Thread the long corridors without losing the exit.",
# #         "map": ["....#", "..#..", "#....", "..##.", ".#..."],
# #         "start": (4, 3), "exit": (1, 0), "par": 21,
# #     },
# #     {
# #         "name": "VIOLET CIRCUIT", "hint": "Plan around the blocked corners and shifting center lanes.",
# #         "map": [".#...", "....#", ".#...", "..##.", "#...."],
# #         "start": (3, 0), "exit": (4, 1), "par": 22,
# #     },
# #     {
# #         "name": "SPLIT SECTOR", "hint": "The exit starts far away. Build a route across the grid.",
# #         "map": ["..#.#", "....#", "#.#..", "....#", ".#..."],
# #         "start": (4, 4), "exit": (0, 0), "par": 22,
# #     },
# #     {
# #         "name": "DEEP CURRENT", "hint": "Long shifts, tight turns. Keep the whole board in mind.",
# #         "map": [".....", ".##..", ".##..", "..#..", "#...."],
# #         "start": (3, 0), "exit": (3, 1), "par": 23,
# #     },
# #     {
# #         "name": "HARD RESET", "hint": "One of the longest routes. Look for the hidden crossing.",
# #         "map": ["....#", ".##..", ".###.", ".....", "....."],
# #         "start": (0, 1), "exit": (1, 3), "par": 23,
# #     },
# #     {
# #         "name": "ENDLESS FLUX", "hint": "Expert route. Let each corridor shift set up the next.",
# #         "map": ["#....", "..##.", ".###.", ".....", "..#.."],
# #         "start": (0, 2), "exit": (1, 1), "par": 24,
# #     },
# #     {
# #         "name": "ENDLESS FLUX // MIRROR", "hint": "The final board, reflected. Expect a familiar shape to behave differently.",
# #         "map": ["....#", ".##..", ".###.", ".....", "..#.."],
# #         "start": (0, 2), "exit": (1, 3), "par": 24,
# #     },
# #     {
# #         "name": "GLASS SWITCHBACK", "tier": "MEDIUM",
# #         "hint": "The first 6×6 board. Use the long top lane to pull the exit across.",
# #         "map": ["..##.#", "..#...", ".....#", "...#..", "#.#...", ".#...."],
# #         "start": (0, 1), "exit": (4, 5), "par": 8,
# #     },
# #     {
# #         "name": "CROSSWIND", "tier": "MEDIUM",
# #         "hint": "Two routes cross once. Set up the exit before turning down.",
# #         "map": ["..##.#", ".....#", ".#.#..", ".#...#", "..#.#.", ".#...."],
# #         "start": (5, 4), "exit": (3, 0), "par": 9,
# #     },
# #     {
# #         "name": "BROKEN COMPASS", "tier": "MEDIUM",
# #         "hint": "The lower chamber wraps around. Track which side the exit will reach.",
# #         "map": ["......", "...#.#", "...#.#", ".#..#.", ".....#", ".##..."],
# #         "start": (5, 5), "exit": (5, 0), "par": 10,
# #     },
# #     {
# #         "name": "TWIN CHAMBERS", "tier": "MEDIUM",
# #         "hint": "The middle wall divides the board. Transfer the exit at the opening.",
# #         "map": ["#....#", ".....#", "#...#.", "..#..#", ".....#", ".#..##"],
# #         "start": (1, 1), "exit": (3, 4), "par": 11,
# #     },
# #     {
# #         "name": "COLD CIRCUIT", "tier": "MEDIUM",
# #         "hint": "A narrow route connects the top and bottom halves. Time the crossing.",
# #         "map": ["..###.", "#...#.", "...#.#", ".###..", ".....#", "#..#.#"],
# #         "start": (3, 5), "exit": (1, 2), "par": 12,
# #     },
# #     {
# #         "name": "MIRROR WELL", "tier": "MEDIUM",
# #         "hint": "The two sides look alike, but the exit starts on the opposite current.",
# #         "map": ["#.....", "......", ".##..#", ".#.#..", "..##.#", "..#.#."],
# #         "start": (1, 4), "exit": (5, 1), "par": 13,
# #     },
# #     {
# #         "name": "SILENT HALL", "tier": "HARD",
# #         "hint": "The side halls dead-end. Use the central bend to change lanes.",
# #         "map": ["......", "###.#.", "..##..", "..###.", "....#.", "#....."],
# #         "start": (0, 4), "exit": (4, 2), "par": 14,
# #     },
# #     {
# #         "name": "FRACTURE POINT", "tier": "HARD",
# #         "hint": "The open center is deceptive. Shift the exit around the broken ring.",
# #         "map": ["..##..", "..#...", ".....#", "##....", "....##", "..#..."],
# #         "start": (1, 4), "exit": (5, 0), "par": 15,
# #     },
# #     {
# #         "name": "BLACK GLASS", "tier": "HARD",
# #         "hint": "Three routes collapse into one. Plan the final approach before entering.",
# #         "map": [".##...", "......", "#..#.#", "####..", ".##..#", "...#.."],
# #         "start": (5, 5), "exit": (2, 2), "par": 16,
# #     },
# #     {
# #         "name": "ORBITAL LOCK", "tier": "HARD",
# #         "hint": "Work around the sealed center. Your route changes the exit's orbit.",
# #         "map": ["..##.#", "......", "##....", "......", "##....", "......"],
# #         "start": (5, 5), "exit": (0, 0), "par": 17,
# #     },
# #     {
# #         "name": "RIFT NETWORK", "tier": "HARD",
# #         "hint": "The middle lanes cross twice. Use one crossing to set up the next.",
# #         "map": ["#.##..", ".#....", "#...##", "..#...", ".##.#.", "...#.#"],
# #         "start": (3, 0), "exit": (0, 5), "par": 18,
# #     },
# #     {
# #         "name": "OFFSET VAULT", "tier": "HARD",
# #         "hint": "A staggered maze with no straight shot. Keep the exit's row in mind.",
# #         "map": ["#...#.", "..#...", ".#.#..", "....#.", "##....", "..#..."],
# #         "start": (3, 0), "exit": (1, 1), "par": 19,
# #     },
# #     {
# #         "name": "SIXTH SENSE", "tier": "HARDER",
# #         "hint": "Two isolated bands share one shifting column. Use it as a handoff.",
# #         "map": ["#.#..#", ".#....", "..#.#.", "......", "..##..", "......"],
# #         "start": (5, 1), "exit": (0, 4), "par": 20,
# #     },
# #     {
# #         "name": "UNDERTOW", "tier": "HARDER",
# #         "hint": "The lower-right pocket is a trap unless you redirect the exit first.",
# #         "map": ["..##.#", "..##..", "#.....", "..###.", ".##...", "....#."],
# #         "start": (4, 3), "exit": (3, 1), "par": 21,
# #     },
# #     {
# #         "name": "GLITCH GARDEN", "tier": "HARDER",
# #         "hint": "A moving exit inside a pocket. Enter the pocket from the correct side.",
# #         "map": ["..##..", ".....#", "...#..", ".#.#.#", "...#..", ".#...."],
# #         "start": (2, 5), "exit": (4, 5), "par": 22,
# #     },
# #     {
# #         "name": "BROKEN HELIX", "tier": "HARDER",
# #         "hint": "The spiral is interrupted twice. Carry the exit through both breaks.",
# #         "map": ["......", "..##..", "##....", "#.....", "#.....", ".....#"],
# #         "start": (5, 0), "exit": (1, 0), "par": 23,
# #     },
# #     {
# #         "name": "NIGHT SHIFT", "tier": "HARDER",
# #         "hint": "There is no safe straight line. Alternate lanes to keep the portal close.",
# #         "map": ["#.....", "..###.", ".#....", "..##..", "#..#..", ".....#"],
# #         "start": (4, 2), "exit": (1, 1), "par": 24,
# #     },
# #     {
# #         "name": "DEEP MAZE", "tier": "HARDER",
# #         "hint": "Longer than the previous board. Watch for a route through the lower chamber.",
# #         "map": ["#.#..#", "..##..", "...#..", "#.#..#", "...#..", "......"],
# #         "start": (2, 0), "exit": (1, 5), "par": 26,
# #     },
# #     {
# #         "name": "FAULT LINE", "tier": "HARDEST",
# #         "hint": "Every crossing matters. A wrong turn can send the exit to the far edge.",
# #         "map": [".#....", ".#..#.", "..#.#.", ".....#", "..#.##", "......"],
# #         "start": (1, 0), "exit": (0, 2), "par": 27,
# #     },
# #     {
# #         "name": "LAST LIGHT", "tier": "HARDEST",
# #         "hint": "The bottom row looks open, but reaching it at the right time is the puzzle.",
# #         "map": ["....#.", "##....", "...#..", "...##.", ".###..", "..##.."],
# #         "start": (5, 0), "exit": (5, 4), "par": 28,
# #     },
# #     {
# #         "name": "NO RETURN", "tier": "HARDEST",
# #         "hint": "A long route with several false approaches. Stay patient and track both positions.",
# #         "map": ["......", "..#.#.", "##....", "...#..", ".#....", "..#..#"],
# #         "start": (5, 3), "exit": (1, 0), "par": 29,
# #     },
# #     {
# #         "name": "DEAD SIGNAL", "tier": "HARDEST",
# #         "hint": "Six connected lanes, many dead ends. Set up each shift before taking it.",
# #         "map": [".#..#.", "..#.##", "..#...", ".#....", "..#.#.", "......"],
# #         "start": (5, 3), "exit": (1, 1), "par": 30,
# #     },
# #     {
# #         "name": "ZERO HOUR", "tier": "HARDEST",
# #         "hint": "The exit is hidden behind a long sequence of corridor handoffs.",
# #         "map": ["....#.", "..##..", ".#....", "..#.#.", "......", ".##.##"],
# #         "start": (1, 4), "exit": (0, 1), "par": 34,
# #     },
# #     {
# #         "name": "THE IMPOSSIBLE LOOP", "tier": "HARDEST",
# #         "hint": "Final challenge: follow the loop, but do not let it carry you past the exit.",
# #         "map": [".#....", "#..#..", "..#.#.", ".#....", "..#.##", "#....."],
# #         "start": (3, 3), "exit": (1, 1), "par": 47,
# #     },
# # ]

# # N = 5
# # CELL = 92
# # GAP = 9
# # PAD = 18
# # BOARD_SIZE = PAD * 2 + N * CELL + (N - 1) * GAP
# # BG = "#090d16"
# # PANEL = "#111a29"
# # PANEL_2 = "#172337"
# # TEXT = "#edf4ff"
# # MUTED = "#91a1ba"
# # TEAL = "#65f7d1"
# # PINK = "#ff68c8"
# # PURPLE = "#a58bff"
# # BLUE = "#65b8ff"
# # GOLD = "#ffd76a"
# # ROOM_COLORS = ["#173047", "#1b3540", "#252c49", "#203a36"]

# # class ShiftRoom:
# #     def __init__(self, root):
# #         self.root = root
# #         root.title("SHIFT//ROOM  |  A corridor-shifting puzzle")
# #         root.configure(bg=BG)
# #         root.resizable(False, False)
# #         self.level_index = 0
# #         self.level_page = 0
# #         self.unlocked = 0
# #         self.completed = set()
# #         self.level_stars = {}
# #         self.busy = False
# #         self.animation = None
# #         self.player_motion = None
# #         self.moves = 0
# #         self.won = False
# #         self.pulse = 0
# #         self.message = "READY WHEN YOU ARE."
# #         self.message_color = TEAL
# #         self.load_level(0)
# #         self.build_ui()
# #         self.draw_board()
# #         self.root.bind("<Up>", lambda _e: self.move(-1, 0))
# #         self.root.bind("<Down>", lambda _e: self.move(1, 0))
# #         self.root.bind("<Left>", lambda _e: self.move(0, -1))
# #         self.root.bind("<Right>", lambda _e: self.move(0, 1))
# #         self.root.bind("<w>", lambda _e: self.move(-1, 0))
# #         self.root.bind("<s>", lambda _e: self.move(1, 0))
# #         self.root.bind("<a>", lambda _e: self.move(0, -1))
# #         self.root.bind("<d>", lambda _e: self.move(0, 1))
# #         self.root.bind("<r>", lambda _e: self.reset_level())
# #         self.root.bind("<Return>", lambda _e: self.next_level())
# #         self.animate_idle()

# #     def load_level(self, index):
# #         self.level_index = index
# #         spec = LEVELS[index]
# #         self.size = len(spec["map"])
# #         self.cell_size = (BOARD_SIZE - 2*PAD - (self.size-1)*GAP) / self.size
# #         self.floor = [list(row) for row in spec["map"]]
# #         self.tiles = [[(r * 3 + c * 2 + index) % len(ROOM_COLORS)
# #                        for c in range(self.size)] for r in range(self.size)]
# #         self.player = spec["start"]
# #         self.exit = spec["exit"]
# #         self.moves = 0
# #         self.won = False
# #         self.busy = False
# #         self.animation = None
# #         self.player_motion = None
# #         self.star_award = None
# #         self.message = spec["hint"].upper()
# #         self.message_color = TEAL

# #     def build_ui(self):
# #         outer = tk.Frame(self.root, bg=BG, padx=24, pady=18)
# #         outer.pack()
# #         header = tk.Frame(outer, bg=BG)
# #         header.pack(fill="x", pady=(0, 15))
# #         title = tk.Frame(header, bg=BG)
# #         title.pack(side="left")
# #         tk.Label(title, text="SHIFT", bg=BG, fg=TEXT,
# #                  font=("Consolas", 27, "bold")).pack(side="left")
# #         tk.Label(title, text="//ROOM", bg=BG, fg=TEAL,
# #                  font=("Consolas", 27, "bold")).pack(side="left")
# #         tk.Label(header, text="A CORRIDOR-SHIFTING PUZZLE", bg=BG, fg=MUTED,
# #                  font=("Consolas", 10, "bold")).pack(side="right", pady=(16, 0))

# #         body = tk.Frame(outer, bg=BG)
# #         body.pack()
# #         self.canvas = tk.Canvas(body, width=BOARD_SIZE, height=BOARD_SIZE,
# #                                 bg=BG, highlightthickness=0)
# #         self.canvas.pack(side="left", padx=(0, 20))
# #         self.panel = tk.Frame(body, bg=BG, width=310)
# #         self.panel.pack(side="left", fill="y")
# #         self.panel.pack_propagate(False)

# #         self.stage_label = tk.Label(self.panel, text="", bg=BG, fg=TEAL,
# #                                     font=("Consolas", 10, "bold"), anchor="w")
# #         self.stage_label.pack(fill="x", pady=(2, 5))
# #         self.level_title = tk.Label(self.panel, text="", bg=BG, fg=TEXT,
# #                                     font=("Consolas", 20, "bold"), anchor="w", wraplength=300)
# #         self.level_title.pack(fill="x")

# #         stat = tk.Frame(self.panel, bg=PANEL, padx=14, pady=12)
# #         stat.pack(fill="x", pady=(15, 12))
# #         tk.Label(stat, text="MOVES / PAR", bg=PANEL, fg=MUTED,
# #                  font=("Consolas", 9, "bold")).pack(side="left")
# #         self.moves_label = tk.Label(stat, text="00", bg=PANEL, fg=TEAL,
# #                                     font=("Consolas", 21, "bold"))
# #         self.moves_label.pack(side="right")

# #         tk.Label(self.panel, text="HOW TO PLAY", bg=BG, fg=PURPLE,
# #                  font=("Consolas", 10, "bold"), anchor="w").pack(fill="x", pady=(5, 7))
# #         rules = ("Move into an open room. The corridor slides back.\n"
# #                  "Walls stay fixed; catch the glowing exit.\n\n"
# #                  "Stars: PAR = 3; PAR+1–2 = 2; more = 1.")
# #         tk.Label(self.panel, text=rules, bg=BG, fg=TEXT, justify="left",
# #                  font=("Segoe UI", 10), anchor="w", wraplength=300).pack(fill="x")

# #         tk.Label(self.panel, text="LEVEL SELECT", bg=BG, fg=PURPLE,
# #                  font=("Consolas", 10, "bold"), anchor="w").pack(fill="x", pady=(20, 8))
# #         self.level_canvas = tk.Canvas(self.panel, width=306, height=134,
# #                                       bg=BG, highlightthickness=0)
# #         self.level_canvas.pack(fill="x")
# #         self.level_canvas.bind("<Button-1>", self.pick_level)

# #         self.hint_box = tk.Frame(self.panel, bg=PANEL, padx=13, pady=11)
# #         self.hint_box.pack(fill="x", pady=(12, 0))
# #         tk.Label(self.hint_box, text="CURRENT TRANSMISSION", bg=PANEL,
# #                  fg=MUTED, font=("Consolas", 8, "bold"), anchor="w").pack(fill="x")
# #         self.hint_label = tk.Label(self.hint_box, text="", bg=PANEL, fg=TEXT,
# #                                    font=("Segoe UI", 10), justify="left", anchor="w",
# #                                    wraplength=280, height=2)
# #         self.hint_label.pack(fill="x", pady=(5, 0))

# #         bottom = tk.Frame(self.panel, bg=BG)
# #         bottom.pack(fill="x", side="bottom", pady=(12, 0))
# #         self.action_button = tk.Button(bottom, text="RESTART   [R]", command=self.reset_level,
# #             bg=PANEL_2, fg=TEXT, activebackground="#263957", activeforeground=TEXT,
# #             relief="flat", padx=12, pady=9, font=("Consolas", 9, "bold"), cursor="hand2")
# #         self.action_button.pack(side="left", fill="x", expand=True, padx=(0, 6))
# #         self.next_button = tk.Button(bottom, text="NEXT LEVEL  [ENTER]", command=self.next_level,
# #             bg="#164438", fg=TEAL, activebackground="#205946", activeforeground=TEXT,
# #             relief="flat", padx=10, pady=9, font=("Consolas", 9, "bold"), cursor="hand2",
# #             state="disabled")
# #         self.next_button.pack(side="left", fill="x", expand=True)

# #         self.status_label = tk.Label(outer, text="", bg=BG, fg=TEAL,
# #                                      font=("Consolas", 9, "bold"), anchor="w")
# #         self.status_label.pack(fill="x", pady=(10, 0))

# #     def cell_xy(self, r, c):
# #         pitch = self.cell_size + GAP
# #         return PAD + c * pitch, PAD + r * pitch

# #     def draw_tile(self, r, c, tile_id, shift=None):
# #         x, y = self.cell_xy(r, c)
# #         if shift:
# #             axis, fixed, lo, hi, direction, progress = (shift[k] for k in
# #                 ("axis", "fixed", "lo", "hi", "direction", "progress"))
# #             moving = (r == fixed) if axis == "row" else (c == fixed)
# #             index = c if axis == "row" else r
# #             if moving and lo <= index <= hi:
# #                 raw = index + direction * progress
# #                 length = hi - lo + 1
# #                 positions = [raw]
# #                 if raw < lo:
# #                     positions.append(raw + length)
# #                 elif raw > hi:
# #                     positions.append(raw - length)
# #                 for pos in positions:
# #                     if axis == "row":
# #                         px = x + (pos - c) * (self.cell_size + GAP)
# #                         py = y
# #                     else:
# #                         px = x
# #                         py = y + (pos - r) * (self.cell_size + GAP)
# #                     if lo - 0.9 <= pos <= hi + 0.9:
# #                         self.draw_room(px, py, tile_id)
# #                 return
# #         self.draw_room(x, y, tile_id)

# #     def draw_room(self, x, y, tile_id):
# #         self.canvas.create_rectangle(x, y, x + self.cell_size, y + self.cell_size,
# #             fill=ROOM_COLORS[tile_id], outline="#2e4963", width=1)
# #         self.draw_glyph(x, y, tile_id)

# #     def draw_glyph(self, x, y, tile_id):
# #         # Thin traces, nodes and a moving color tile give the board a sci-fi console look.
# #         accent = ["#4a9ac0", "#42aa9b", "#8270c5", "#59a982"][tile_id]
# #         cell = self.cell_size
# #         cx, cy = x + cell/2, y + cell/2
# #         ring = cell * 19 / 92
# #         dot = cell * 4 / 92
# #         arm = cell * 30 / 92
# #         arm_inner = cell * 21 / 92
# #         self.canvas.create_oval(cx-ring, cy-ring, cx+ring, cy+ring,
# #                                 outline=accent, width=2)
# #         self.canvas.create_oval(cx-dot, cy-dot, cx+dot, cy+dot,
# #                                 fill=accent, outline="")
# #         self.canvas.create_line(cx-arm, cy, cx-arm_inner, cy, fill=accent, width=2)
# #         self.canvas.create_line(cx+arm_inner, cy, cx+arm, cy, fill=accent, width=2)
# #         self.canvas.create_line(cx, cy-arm, cx, cy-arm_inner, fill=accent, width=2)
# #         self.canvas.create_line(cx, cy+arm_inner, cx, cy+arm, fill=accent, width=2)
# #         self.canvas.create_text(x+cell*11/92, y+cell*10/92, text=f"{tile_id+1:02}", anchor="nw",
# #                                 fill="#7590aa", font=("Consolas", 7, "bold"))

# #     def draw_board(self):
# #         self.canvas.delete("all")
# #         self.canvas.create_rectangle(4, 4, BOARD_SIZE-4, BOARD_SIZE-4,
# #                                      fill="#0b1220", outline="#1c2b40", width=2)
# #         cell = self.cell_size
# #         shift = self.animation if self.animation and self.animation["kind"] == "shift" else None
# #         for r in range(self.size):
# #             for c in range(self.size):
# #                 x, y = self.cell_xy(r, c)
# #                 if self.floor[r][c] == "#":
# #                     self.canvas.create_rectangle(x, y, x+cell, y+cell,
# #                         fill="#101725", outline="#27334a", width=2)
# #                     inset = cell * 24 / 92
# #                     self.canvas.create_line(x+inset, y+inset, x+cell-inset, y+cell-inset,
# #                                             fill="#344057", width=3)
# #                     self.canvas.create_line(x+cell-inset, y+inset, x+inset, y+cell-inset,
# #                                             fill="#344057", width=3)
# #                     dot = cell * 3 / 92
# #                     self.canvas.create_oval(x+cell/2-dot, y+cell/2-dot,
# #                                             x+cell/2+dot, y+cell/2+dot,
# #                                             fill="#58647b", outline="")
# #                 else:
# #                     self.canvas.create_rectangle(x, y, x+cell, y+cell,
# #                         fill="#111b2a", outline="#1e3044", width=1)
# #                     tile_id = self.tiles[r][c]
# #                     if shift:
# #                         if shift["axis"] == "row" and r == shift["fixed"] and shift["lo"] <= c <= shift["hi"]:
# #                             tile_id = shift["old_tiles"][r][c]
# #                         elif shift["axis"] == "col" and c == shift["fixed"] and shift["lo"] <= r <= shift["hi"]:
# #                             tile_id = shift["old_tiles"][r][c]
# #                     self.draw_tile(r, c, tile_id, shift)

# #         # Keep blockers visually fixed above any room tiles sliding past them.
# #         for r in range(self.size):
# #             for c in range(self.size):
# #                 if self.floor[r][c] == "#":
# #                     x, y = self.cell_xy(r, c)
# #                     self.canvas.create_rectangle(x, y, x+cell, y+cell,
# #                         fill="#101725", outline="#27334a", width=2)
# #                     inset = cell * 24 / 92
# #                     self.canvas.create_line(x+inset, y+inset, x+cell-inset, y+cell-inset,
# #                                             fill="#344057", width=3)
# #                     self.canvas.create_line(x+cell-inset, y+inset, x+inset, y+cell-inset,
# #                                             fill="#344057", width=3)
# #                     dot = cell * 3 / 92
# #                     self.canvas.create_oval(x+cell/2-dot, y+cell/2-dot,
# #                                             x+cell/2+dot, y+cell/2+dot,
# #                                             fill="#58647b", outline="")

# #         # The start beacon stays where this run began.
# #         sr, sc = LEVELS[self.level_index]["start"]
# #         sx, sy = self.cell_xy(sr, sc)
# #         self.canvas.create_text(sx+cell*10/92, sy+cell-cell*10/92, text="IN",
# #             anchor="sw", fill="#d3a9ff", font=("Consolas", 8, "bold"))

# #         er, ec = self.exit
# #         if shift:
# #             axis, fixed, lo, hi, direction, progress = (shift[k] for k in
# #                 ("axis", "fixed", "lo", "hi", "direction", "progress"))
# #             er, ec = shift["old_exit"]
# #             moving = (er == fixed) if axis == "row" else (ec == fixed)
# #             along = ec if axis == "row" else er
# #             if moving and lo <= along <= hi:
# #                 along_pos = along + direction * progress
# #                 length = hi - lo + 1
# #                 if along_pos < lo:
# #                     along_pos += length
# #                 elif along_pos > hi:
# #                     along_pos -= length
# #                 if axis == "row": er, ec = er, along_pos
# #                 else: er, ec = along_pos, ec
# #         ex, ey = self.cell_xy(er, ec)
# #         pulse = 2 + 2 * (0.5 + 0.5 * math.sin(self.pulse)) * cell / 92
# #         margin = cell * 20 / 92
# #         self.canvas.create_oval(ex+margin-pulse, ey+margin-pulse, ex+cell-margin+pulse,
# #                                 ey+cell-margin+pulse, outline="#7548ad", width=3,
# #                                 tags=("exit_pulse",))
# #         margin = cell * 27 / 92
# #         self.canvas.create_oval(ex+margin, ey+margin, ex+cell-margin, ey+cell-margin,
# #                                 fill="#281e48", outline=PURPLE, width=3)
# #         margin = cell * 37 / 92
# #         self.canvas.create_oval(ex+margin, ey+margin, ex+cell-margin, ey+cell-margin,
# #                                 fill=PINK, outline="#ffe3f5", width=2)
# #         self.canvas.create_text(ex+cell/2, ey+cell*12/92, text="EXIT", fill="#f3d9ff",
# #                                 font=("Consolas", 7, "bold"))

# #         pr, pc = self.player
# #         if self.player_motion:
# #             m = self.player_motion
# #             t = m["progress"]
# #             t = t*t*(3-2*t)
# #             pr = m["from"][0] + (m["to"][0]-m["from"][0]) * t
# #             pc = m["from"][1] + (m["to"][1]-m["from"][1]) * t
# #         px = PAD + pc*(cell+GAP) + cell/2
# #         py = PAD + pr*(cell+GAP) + cell/2
# #         glow = (4 + 2 * (0.5 + 0.5 * math.sin(self.pulse + 1.2))) * cell / 92
# #         avatar = cell * 20 / 92
# #         self.canvas.create_oval(px-avatar-glow, py-avatar-glow, px+avatar+glow, py+avatar+glow,
# #                                 fill="#18493f", outline="#327d6b", width=2)
# #         avatar = cell * 17 / 92
# #         self.canvas.create_oval(px-avatar, py-avatar, px+avatar, py+avatar,
# #                                 fill=TEAL, outline="#d6fff4", width=2)
# #         avatar = cell * 5 / 92
# #         self.canvas.create_oval(px-avatar, py-avatar, px+avatar, py+avatar,
# #                                 fill="#effffb", outline="")

# #         if self.star_award:
# #             frame = self.star_award["frame"]
# #             earned = self.star_award["count"]
# #             left, top = BOARD_SIZE*0.14, BOARD_SIZE*0.36
# #             right, bottom = BOARD_SIZE*0.86, BOARD_SIZE*0.65
# #             self.canvas.create_rectangle(left+5, top+6, right+5, bottom+6,
# #                                          fill="#070b13", outline="")
# #             self.canvas.create_rectangle(left, top, right, bottom,
# #                                          fill="#111a29", outline=GOLD, width=2)
# #             self.canvas.create_text(BOARD_SIZE/2, top+27, text="STAGE CLEARED",
# #                                     fill=TEXT, font=("Consolas", 17, "bold"))
# #             diff = self.moves - LEVELS[self.level_index]["par"]
# #             score_text = "PAR MET" if diff <= 0 else f"+{diff} MOVES"
# #             self.canvas.create_text(BOARD_SIZE/2, top+51, text=score_text,
# #                                     fill=GOLD, font=("Consolas", 9, "bold"))
# #             for i, cx in enumerate((BOARD_SIZE/2-74, BOARD_SIZE/2, BOARD_SIZE/2+74)):
# #                 elapsed = frame - i*4
# #                 if i < earned:
# #                     t = max(0.08, min(1.0, elapsed/6))
# #                     bounce = 1 + 0.24 * math.sin(t*math.pi) * (1-t)
# #                     radius = 23 * t * bounce
# #                     fill, outline = GOLD, "#fff1aa"
# #                 else:
# #                     radius = 16
# #                     fill, outline = "#273449", "#58677e"
# #                 self.canvas.create_polygon(self.star_points(cx, top+101, radius),
# #                     fill=fill, outline=outline, width=2)
# #                 if i < earned and 0 <= elapsed <= 6:
# #                     halo = radius + 7 + elapsed
# #                     self.canvas.create_oval(cx-halo, top+101-halo, cx+halo,
# #                         top+101+halo, outline="#d99b41", width=1)

# #         spec = LEVELS[self.level_index]
# #         tier = f"  ·  {spec['tier']}" if "tier" in spec else ""
# #         self.stage_label.config(text=f"STAGE {self.level_index+1:02}  /  {len(LEVELS):02}{tier}")
# #         self.level_title.config(text=spec["name"])
# #         self.moves_label.config(text=f"{self.moves:02} / {spec['par']:02}")
# #         self.hint_label.config(text=spec["hint"])
# #         self.status_label.config(text=self.message, fg=self.message_color)
# #         self.draw_level_select()

# #     def draw_level_select(self):
# #         c = self.level_canvas
# #         c.delete("all")
# #         for slot in range(8):
# #             i = self.level_page * 8 + slot
# #             col, row = slot % 4, slot // 4
# #             x, y = 2 + col*75, 2 + row*49
# #             unlocked = i < len(LEVELS) and i <= self.unlocked
# #             selected = i == self.level_index
# #             completed = i in self.completed
# #             fill = "#1d3b3a" if selected else (PANEL_2 if unlocked else "#111723")
# #             outline = TEAL if selected else ("#34506b" if unlocked else "#202a39")
# #             c.create_rectangle(x, y, x+68, y+40, fill=fill, outline=outline, width=2)
# #             label = (("★" * self.level_stars.get(i, 1)) if completed
# #                      else (f"{i+1:02}" if unlocked else "· ·")) if i < len(LEVELS) else ""
# #             c.create_text(x+34, y+20, text=label,
# #                 fill=GOLD if completed else (TEAL if selected else (TEXT if unlocked else "#59667a")),
# #                 font=("Consolas", 12, "bold"))
# #         pages = (len(LEVELS) + 7) // 8
# #         c.create_rectangle(4, 103, 104, 130, fill=PANEL_2,
# #                            outline="#34506b", width=1)
# #         c.create_text(54, 116, text="‹  PREV", fill=TEXT if self.level_page else "#59667a",
# #                       font=("Consolas", 8, "bold"))
# #         c.create_text(153, 116, text=f"PAGE {self.level_page+1} / {pages}",
# #                       fill=MUTED, font=("Consolas", 8, "bold"))
# #         c.create_rectangle(202, 103, 302, 130, fill=PANEL_2,
# #                            outline="#34506b", width=1)
# #         c.create_text(252, 116, text="NEXT  ›", fill=TEXT if self.level_page+1 < pages else "#59667a",
# #                       font=("Consolas", 8, "bold"))

# #     def pick_level(self, event):
# #         pages = (len(LEVELS) + 7) // 8
# #         if event.y >= 100:
# #             if event.x < 150 and self.level_page > 0:
# #                 self.level_page -= 1
# #             elif event.x >= 200 and self.level_page + 1 < pages:
# #                 self.level_page += 1
# #             self.draw_level_select()
# #             return
# #         col = max(0, min(3, (event.x-2)//75))
# #         row = max(0, min(1, (event.y-2)//49))
# #         index = self.level_page * 8 + int(row*4+col)
# #         if index <= self.unlocked and index < len(LEVELS) and not self.busy:
# #             self.load_level(index)
# #             self.message = "STAGE LOADED. FIND THE EXIT."
# #             self.message_color = TEAL
# #             self.next_button.config(state="disabled", text="NEXT LEVEL  [ENTER]")
# #             self.draw_board()

# #     def find_segment(self, r, c, dr, dc):
# #         if dc:
# #             lo = hi = c
# #             while lo > 0 and self.floor[r][lo-1] != "#": lo -= 1
# #             while hi < self.size-1 and self.floor[r][hi+1] != "#": hi += 1
# #             return "row", r, lo, hi
# #         lo = hi = r
# #         while lo > 0 and self.floor[lo-1][c] != "#": lo -= 1
# #         while hi < self.size-1 and self.floor[hi+1][c] != "#": hi += 1
# #         return "col", c, lo, hi

# #     def move(self, dr, dc):
# #         if self.busy or self.won:
# #             return
# #         r, c = self.player
# #         nr, nc = r+dr, c+dc
# #         if not (0 <= nr < self.size and 0 <= nc < self.size) or self.floor[nr][nc] == "#":
# #             self.message = "WALL BLOCKED THAT MOVE. TRY ANOTHER LANE."
# #             self.message_color = PINK
# #             self.draw_board()
# #             self.root.after(550, self.clear_status)
# #             return
# #         self.busy = True
# #         self.last_move_delta = (dr, dc)
# #         self.last_shift_direction = -dc if dc else -dr
# #         self.moves += 1
# #         self.message = "ROOM SHIFT INCOMING..."
# #         self.message_color = BLUE
# #         self.player_motion = {"from": (r, c), "to": (nr, nc), "progress": 0.0}
# #         self.draw_board()
# #         self.animate_player(0)

# #     def animate_player(self, frame):
# #         steps = 5
# #         if frame <= steps:
# #             self.player_motion["progress"] = frame / steps
# #             self.draw_board()
# #             self.root.after(12, lambda: self.animate_player(frame+1))
# #             return
# #         self.player = self.player_motion["to"]
# #         self.player_motion = None
# #         self.begin_shift()

# #     def begin_shift(self):
# #         r, c = self.player
# #         # Direction opposite the player's step, within the open corridor segment.
# #         # The previous position is recoverable from the final movement destination.
# #         # Store last direction from the animated move before clearing it.
# #         # Direction is assigned by move() below.
# #         direction = self.last_shift_direction
# #         axis, fixed, lo, hi = self.find_segment(r, c, *self.last_move_delta)
# #         old_tiles = [row[:] for row in self.tiles]
# #         line = self.tiles[r][lo:hi+1] if axis == "row" else [self.tiles[i][c] for i in range(lo, hi+1)]
# #         old_exit = self.exit
# #         new_line = line[-direction:] + line[:-direction]
# #         # direction is +1 for right/down and -1 for left/up; list rotation follows it.
# #         if axis == "row":
# #             self.tiles[r][lo:hi+1] = new_line
# #         else:
# #             for i, value in enumerate(new_line): self.tiles[lo+i][c] = value
# #         er, ec = self.exit
# #         if axis == "row" and er == r and lo <= ec <= hi:
# #             ec = lo + ((ec-lo+direction) % (hi-lo+1))
# #         elif axis == "col" and ec == c and lo <= er <= hi:
# #             er = lo + ((er-lo+direction) % (hi-lo+1))
# #         self.exit = (er, ec)
# #         self.animation = {"kind": "shift", "axis": axis, "fixed": fixed,
# #                           "lo": lo, "hi": hi, "direction": direction,
# #                           "progress": 0.0, "old_exit": old_exit,
# #                           "old_tiles": old_tiles}
# #         self.draw_board()
# #         self.animate_shift(0)

# #     def animate_shift(self, frame):
# #         steps = 7
# #         if frame <= steps:
# #             t = frame / steps
# #             self.animation["progress"] = t*t*(3-2*t)
# #             self.draw_board()
# #             self.root.after(14, lambda: self.animate_shift(frame+1))
# #             return
# #         self.animation = None
# #         self.busy = False
# #         if self.player == self.exit:
# #             self.won = True
# #             self.completed.add(self.level_index)
# #             self.unlocked = min(len(LEVELS)-1, max(self.unlocked, self.level_index+1))
# #             earned = self.stars_for(self.level_index, self.moves)
# #             self.level_stars[self.level_index] = max(
# #                 self.level_stars.get(self.level_index, 0), earned)
# #             self.star_award = {"count": earned, "frame": 0}
# #             self.message = "EXIT CAUGHT! NICE SHIFT."
# #             self.message_color = TEAL
# #             if self.level_index + 1 < len(LEVELS):
# #                 self.next_button.config(state="normal", text="NEXT LEVEL  [ENTER]")
# #             else:
# #                 self.next_button.config(state="disabled", text="ALL STAGES CLEARED")
# #         else:
# #             self.message = "CORRIDOR SHIFTED. WHERE WILL THE EXIT GO NEXT?"
# #             self.message_color = BLUE
# #         self.draw_board()
# #         if self.star_award:
# #             self.animate_star_award(0)

# #     @staticmethod
# #     def stars_for(level_index, moves):
# #         par = LEVELS[level_index]["par"]
# #         if moves <= par:
# #             return 3
# #         if moves <= par + 2:
# #             return 2
# #         return 1

# #     @staticmethod
# #     def star_points(cx, cy, radius):
# #         points = []
# #         inner = radius * 0.44
# #         for i in range(10):
# #             angle = -math.pi/2 + i*math.pi/5
# #             r = radius if i % 2 == 0 else inner
# #             points.extend((cx + math.cos(angle)*r, cy + math.sin(angle)*r))
# #         return points

# #     def animate_star_award(self, frame):
# #         if not self.star_award:
# #             return
# #         self.star_award["frame"] = frame
# #         self.draw_board()
# #         if frame < 18:
# #             self.root.after(55, lambda: self.animate_star_award(frame+1))
# #         else:
# #             self.star_award = None
# #             self.draw_board()

# #     def clear_status(self):
# #         if not self.busy and not self.won:
# #             self.message = LEVELS[self.level_index]["hint"].upper()
# #             self.message_color = TEAL
# #             self.draw_board()

# #     def reset_level(self):
# #         self.load_level(self.level_index)
# #         self.message = "STAGE RESET. TRY A NEW ROUTE."
# #         self.message_color = TEAL
# #         self.next_button.config(state="disabled", text="NEXT LEVEL  [ENTER]")
# #         self.draw_board()

# #     def next_level(self):
# #         if self.level_index in self.completed and self.level_index+1 < len(LEVELS):
# #             self.load_level(self.level_index+1)
# #             self.level_page = self.level_index // 8
# #             self.message = "NEW STAGE LOADED. YOU'VE GOT THIS."
# #             self.message_color = TEAL
# #             self.next_button.config(state="disabled", text="NEXT LEVEL  [ENTER]")
# #             self.draw_board()

# #     def animate_idle(self):
# #         self.pulse += 0.19
# #         rings = self.canvas.find_withtag("exit_pulse")
# #         if rings:
# #             coords = self.canvas.coords(rings[0])
# #             if len(coords) == 4:
# #                 cx = (coords[0] + coords[2]) / 2
# #                 cy = (coords[1] + coords[3]) / 2
# #                 radius = (self.cell_size * (0.5 - 20/92) +
# #                           (2 + 2 * (0.5 + 0.5 * math.sin(self.pulse))) * self.cell_size / 92)
# #                 self.canvas.coords(rings[0], cx-radius, cy-radius,
# #                                    cx+radius, cy+radius)
# #         self.root.after(90, self.animate_idle)

# # if __name__ == "__main__":
# #     root = tk.Tk()
# #     game = ShiftRoom(root)
# #     root.mainloop()

# # -------------------------------------------------------------------------------------------

# import math
# import io
# import struct
# import threading
# import tkinter as tk
# import wave

# try:
#     import winsound
# except ImportError:
#     winsound = None

# # SHIFT//ROOM — neon corridor puzzler, built with Python's standard library.

# LEVELS = [
#     {
#         "name": "BOOT SEQUENCE", "hint": "Two right steps. Watch the exit slide toward you.",
#         "map": ["....."] * 5, "start": (2, 0), "exit": (2, 4), "par": 2,
#     },
#     {
#         "name": "SPLIT DECISION", "hint": "Walls split corridors. Turn around the middle block.",
#         "map": ["#....", "..#.#", ".....", "#.#..", ".#..."],
#         "start": (2, 4), "exit": (2, 1), "par": 4,
#     },
#     {
#         "name": "CROSS CURRENT", "hint": "Use the vertical lane to pull the exit into reach.",
#         "map": [".#...", ".....", "#.#.#", "#.#..", "....."],
#         "start": (2, 3), "exit": (3, 4), "par": 7,
#     },
#     {
#         "name": "THE DETOUR", "hint": "A short corridor can sling the exit around a corner.",
#         "map": [".....", ".....", ".#.#.", "..#..", "...##"],
#         "start": (3, 1), "exit": (3, 4), "par": 8,
#     },
#     {
#         "name": "ECHO CHAMBER", "hint": "Plan two turns ahead. Every move shifts a whole lane.",
#         "map": [".....", ".....", "##...", "..#..", "....."],
#         "start": (2, 4), "exit": (3, 1), "par": 11,
#     },
#     {
#         "name": "NARROW SIGNAL", "hint": "Read the gaps. The exit can move through crossings.",
#         "map": ["#....", "#.#..", "..###", ".#...", "....."],
#         "start": (4, 2), "exit": (0, 4), "par": 13,
#     },
#     {
#         "name": "OFFSET ENGINE", "hint": "Several lanes interact. Watch where the portal will land.",
#         "map": ["...##", "..#..", ".#..#", "..#..", "#...."],
#         "start": (3, 3), "exit": (1, 1), "par": 14,
#     },
#     {
#         "name": "FINAL FLUX", "hint": "The whole board is in play. Think, shift, repeat.",
#         "map": ["#....", "..#..", ".#...", ".....", ".#..."],
#         "start": (3, 3), "exit": (1, 1), "par": 16,
#     },
#     {
#         "name": "SLOW BURN", "hint": "Long route, narrow timing. Let the corridor do the work.",
#         "map": [".....", ".....", "...#.", "..#..", "....#"],
#         "start": (1, 0), "exit": (3, 3), "par": 17,
#     },
#     {
#         "name": "DEAD END LOOP", "hint": "Read the wall pattern before committing to a lane.",
#         "map": ["....#", "..#..", ".#.#.", "..#..", "#...."],
#         "start": (0, 3), "exit": (1, 1), "par": 17,
#     },
#     {
#         "name": "CHAIN REACTION", "hint": "Cross between lanes to redirect the moving exit.",
#         "map": [".....", "...#.", ".##..", "....#", "...#."],
#         "start": (4, 1), "exit": (2, 3), "par": 18,
#     },
#     {
#         "name": "LASER VAULT", "hint": "The center is pinched shut. Route around the outside.",
#         "map": ["#..#.", "....#", ".##..", "..#.#", "....."],
#         "start": (4, 4), "exit": (0, 2), "par": 18,
#     },
#     {
#         "name": "SHIFT LOCK", "hint": "The exit is close on the map. The route is the trick.",
#         "map": ["....#", "..#..", "...#.", ".#.#.", "#...."],
#         "start": (1, 1), "exit": (1, 4), "par": 19,
#     },
#     {
#         "name": "GLASS MAZE", "hint": "Follow the openings, then use their shifts to close the gap.",
#         "map": ["#..#.", "#....", ".#.#.", ".....", "#.#.#"],
#         "start": (3, 1), "exit": (0, 1), "par": 19,
#     },
#     {
#         "name": "NINE LIVES", "hint": "A tight network. Every turn changes the next choice.",
#         "map": ["#....", "#.#..", ".#..#", ".#..#", "...#."],
#         "start": (2, 0), "exit": (0, 4), "par": 20,
#     },
#     {
#         "name": "BLACKOUT", "hint": "Keep track of both your position and the exit's lane.",
#         "map": ["...#.", ".##.#", "...##", "#....", ".##.."],
#         "start": (0, 2), "exit": (4, 3), "par": 20,
#     },
#     {
#         "name": "HOLLOW GRID", "hint": "The crossings are sparse. Each one matters.",
#         "map": ["..#..", ".....", "...#.", ".##..", "....#"],
#         "start": (3, 4), "exit": (4, 3), "par": 21,
#     },
#     {
#         "name": "SIGNAL HUNT", "hint": "Thread the long corridors without losing the exit.",
#         "map": ["....#", "..#..", "#....", "..##.", ".#..."],
#         "start": (4, 3), "exit": (1, 0), "par": 21,
#     },
#     {
#         "name": "VIOLET CIRCUIT", "hint": "Plan around the blocked corners and shifting center lanes.",
#         "map": [".#...", "....#", ".#...", "..##.", "#...."],
#         "start": (3, 0), "exit": (4, 1), "par": 22,
#     },
#     {
#         "name": "SPLIT SECTOR", "hint": "The exit starts far away. Build a route across the grid.",
#         "map": ["..#.#", "....#", "#.#..", "....#", ".#..."],
#         "start": (4, 4), "exit": (0, 0), "par": 22,
#     },
#     {
#         "name": "DEEP CURRENT", "hint": "Long shifts, tight turns. Keep the whole board in mind.",
#         "map": [".....", ".##..", ".##..", "..#..", "#...."],
#         "start": (3, 0), "exit": (3, 1), "par": 23,
#     },
#     {
#         "name": "HARD RESET", "hint": "One of the longest routes. Look for the hidden crossing.",
#         "map": ["....#", ".##..", ".###.", ".....", "....."],
#         "start": (0, 1), "exit": (1, 3), "par": 23,
#     },
#     {
#         "name": "ENDLESS FLUX", "hint": "Expert route. Let each corridor shift set up the next.",
#         "map": ["#....", "..##.", ".###.", ".....", "..#.."],
#         "start": (0, 2), "exit": (1, 1), "par": 24,
#     },
#     {
#         "name": "ENDLESS FLUX // MIRROR", "hint": "The final board, reflected. Expect a familiar shape to behave differently.",
#         "map": ["....#", ".##..", ".###.", ".....", "..#.."],
#         "start": (0, 2), "exit": (1, 3), "par": 24,
#     },
#     {
#         "name": "GLASS SWITCHBACK", "tier": "MEDIUM",
#         "hint": "The first 6×6 board. Use the long top lane to pull the exit across.",
#         "map": ["..##.#", "..#...", ".....#", "...#..", "#.#...", ".#...."],
#         "start": (0, 1), "exit": (4, 5), "par": 8,
#     },
#     {
#         "name": "CROSSWIND", "tier": "MEDIUM",
#         "hint": "Two routes cross once. Set up the exit before turning down.",
#         "map": ["..##.#", ".....#", ".#.#..", ".#...#", "..#.#.", ".#...."],
#         "start": (5, 4), "exit": (3, 0), "par": 9,
#     },
#     {
#         "name": "BROKEN COMPASS", "tier": "MEDIUM",
#         "hint": "The lower chamber wraps around. Track which side the exit will reach.",
#         "map": ["......", "...#.#", "...#.#", ".#..#.", ".....#", ".##..."],
#         "start": (5, 5), "exit": (5, 0), "par": 10,
#     },
#     {
#         "name": "TWIN CHAMBERS", "tier": "MEDIUM",
#         "hint": "The middle wall divides the board. Transfer the exit at the opening.",
#         "map": ["#....#", ".....#", "#...#.", "..#..#", ".....#", ".#..##"],
#         "start": (1, 1), "exit": (3, 4), "par": 11,
#     },
#     {
#         "name": "COLD CIRCUIT", "tier": "MEDIUM",
#         "hint": "A narrow route connects the top and bottom halves. Time the crossing.",
#         "map": ["..###.", "#...#.", "...#.#", ".###..", ".....#", "#..#.#"],
#         "start": (3, 5), "exit": (1, 2), "par": 12,
#     },
#     {
#         "name": "MIRROR WELL", "tier": "MEDIUM",
#         "hint": "The two sides look alike, but the exit starts on the opposite current.",
#         "map": ["#.....", "......", ".##..#", ".#.#..", "..##.#", "..#.#."],
#         "start": (1, 4), "exit": (5, 1), "par": 13,
#     },
#     {
#         "name": "SILENT HALL", "tier": "HARD",
#         "hint": "The side halls dead-end. Use the central bend to change lanes.",
#         "map": ["......", "###.#.", "..##..", "..###.", "....#.", "#....."],
#         "start": (0, 4), "exit": (4, 2), "par": 14,
#     },
#     {
#         "name": "FRACTURE POINT", "tier": "HARD",
#         "hint": "The open center is deceptive. Shift the exit around the broken ring.",
#         "map": ["..##..", "..#...", ".....#", "##....", "....##", "..#..."],
#         "start": (1, 4), "exit": (5, 0), "par": 15,
#     },
#     {
#         "name": "BLACK GLASS", "tier": "HARD",
#         "hint": "Three routes collapse into one. Plan the final approach before entering.",
#         "map": [".##...", "......", "#..#.#", "####..", ".##..#", "...#.."],
#         "start": (5, 5), "exit": (2, 2), "par": 16,
#     },
#     {
#         "name": "ORBITAL LOCK", "tier": "HARD",
#         "hint": "Work around the sealed center. Your route changes the exit's orbit.",
#         "map": ["..##.#", "......", "##....", "......", "##....", "......"],
#         "start": (5, 5), "exit": (0, 0), "par": 17,
#     },
#     {
#         "name": "RIFT NETWORK", "tier": "HARD",
#         "hint": "The middle lanes cross twice. Use one crossing to set up the next.",
#         "map": ["#.##..", ".#....", "#...##", "..#...", ".##.#.", "...#.#"],
#         "start": (3, 0), "exit": (0, 5), "par": 18,
#     },
#     {
#         "name": "OFFSET VAULT", "tier": "HARD",
#         "hint": "A staggered maze with no straight shot. Keep the exit's row in mind.",
#         "map": ["#...#.", "..#...", ".#.#..", "....#.", "##....", "..#..."],
#         "start": (3, 0), "exit": (1, 1), "par": 19,
#     },
#     {
#         "name": "SIXTH SENSE", "tier": "HARDER",
#         "hint": "Two isolated bands share one shifting column. Use it as a handoff.",
#         "map": ["#.#..#", ".#....", "..#.#.", "......", "..##..", "......"],
#         "start": (5, 1), "exit": (0, 4), "par": 20,
#     },
#     {
#         "name": "UNDERTOW", "tier": "HARDER",
#         "hint": "The lower-right pocket is a trap unless you redirect the exit first.",
#         "map": ["..##.#", "..##..", "#.....", "..###.", ".##...", "....#."],
#         "start": (4, 3), "exit": (3, 1), "par": 21,
#     },
#     {
#         "name": "GLITCH GARDEN", "tier": "HARDER",
#         "hint": "A moving exit inside a pocket. Enter the pocket from the correct side.",
#         "map": ["..##..", ".....#", "...#..", ".#.#.#", "...#..", ".#...."],
#         "start": (2, 5), "exit": (4, 5), "par": 22,
#     },
#     {
#         "name": "BROKEN HELIX", "tier": "HARDER",
#         "hint": "The spiral is interrupted twice. Carry the exit through both breaks.",
#         "map": ["......", "..##..", "##....", "#.....", "#.....", ".....#"],
#         "start": (5, 0), "exit": (1, 0), "par": 23,
#     },
#     {
#         "name": "NIGHT SHIFT", "tier": "HARDER",
#         "hint": "There is no safe straight line. Alternate lanes to keep the portal close.",
#         "map": ["#.....", "..###.", ".#....", "..##..", "#..#..", ".....#"],
#         "start": (4, 2), "exit": (1, 1), "par": 24,
#     },
#     {
#         "name": "DEEP MAZE", "tier": "HARDER",
#         "hint": "Longer than the previous board. Watch for a route through the lower chamber.",
#         "map": ["#.#..#", "..##..", "...#..", "#.#..#", "...#..", "......"],
#         "start": (2, 0), "exit": (1, 5), "par": 26,
#     },
#     {
#         "name": "FAULT LINE", "tier": "HARDEST",
#         "hint": "Every crossing matters. A wrong turn can send the exit to the far edge.",
#         "map": [".#....", ".#..#.", "..#.#.", ".....#", "..#.##", "......"],
#         "start": (1, 0), "exit": (0, 2), "par": 27,
#     },
#     {
#         "name": "LAST LIGHT", "tier": "HARDEST",
#         "hint": "The bottom row looks open, but reaching it at the right time is the puzzle.",
#         "map": ["....#.", "##....", "...#..", "...##.", ".###..", "..##.."],
#         "start": (5, 0), "exit": (5, 4), "par": 28,
#     },
#     {
#         "name": "NO RETURN", "tier": "HARDEST",
#         "hint": "A long route with several false approaches. Stay patient and track both positions.",
#         "map": ["......", "..#.#.", "##....", "...#..", ".#....", "..#..#"],
#         "start": (5, 3), "exit": (1, 0), "par": 29,
#     },
#     {
#         "name": "DEAD SIGNAL", "tier": "HARDEST",
#         "hint": "Six connected lanes, many dead ends. Set up each shift before taking it.",
#         "map": [".#..#.", "..#.##", "..#...", ".#....", "..#.#.", "......"],
#         "start": (5, 3), "exit": (1, 1), "par": 30,
#     },
#     {
#         "name": "ZERO HOUR", "tier": "HARDEST",
#         "hint": "The exit is hidden behind a long sequence of corridor handoffs.",
#         "map": ["....#.", "..##..", ".#....", "..#.#.", "......", ".##.##"],
#         "start": (1, 4), "exit": (0, 1), "par": 34,
#     },
#     {
#         "name": "THE IMPOSSIBLE LOOP", "tier": "HARDEST",
#         "hint": "Final challenge: follow the loop, but do not let it carry you past the exit.",
#         "map": [".#....", "#..#..", "..#.#.", ".#....", "..#.##", "#....."],
#         "start": (3, 3), "exit": (1, 1), "par": 47,
#     },
#     {
#         "name": "BEACON ZERO", "tier": "VERY HARD",
#         "hint": "Collect the five numbered beacons in order, then catch the exit.",
#         "map": [".....##", "##...##", "...#.#.", "...#.#.", ".##....", "..##.##", "..#...."],
#         "start": (5, 4), "exit": (6, 4), "relays": [(0, 4), (5, 0), (4, 6), (2, 6), (3, 4)], "par": 35,
#     },
#     {
#         "name": "FIRST CONTACT", "tier": "VERY HARD",
#         "hint": "The beacons wind through the upper-left pocket before the exit opens.",
#         "map": [".#....#", "..#....", "#.##..#", "..##..#", ".#.#.#.", ".#....#", "...#..."],
#         "start": (1, 6), "exit": (0, 4), "relays": [(1, 0), (0, 0), (3, 4)], "par": 35,
#     },
#     {
#         "name": "COLD START", "tier": "VERY HARD",
#         "hint": "Six relays cross the center. Order matters more than distance.",
#         "map": [".#.#...", ".#.#...", "...#.#.", "..#....", ".......", "##...#.", ".#.#..."],
#         "start": (1, 0), "exit": (6, 2), "relays": [(3, 3), (6, 5), (3, 5), (2, 2), (3, 1), (3, 6)], "par": 36,
#     },
#     {
#         "name": "PRISM ARRAY", "tier": "VERY HARD",
#         "hint": "The relay chain doubles back across the lower half of the board.",
#         "map": ["##.....", ".###...", "#...#.#", "#.#.#.#", ".#.....", "...#.#.", ".....#."],
#         "start": (3, 5), "exit": (4, 2), "relays": [(0, 3), (4, 5), (0, 4), (5, 1), (6, 0), (6, 1)], "par": 36,
#     },
#     {
#         "name": "RUSTED ORBIT", "tier": "VERY HARD",
#         "hint": "The path loops through a narrow orbit. Secure every relay on the way.",
#         "map": [".##....", "##.#...", ".#...#.", "...#...", ".......", ".#.#...", "#...###"],
#         "start": (1, 4), "exit": (1, 2), "relays": [(4, 1), (5, 0), (6, 2), (2, 6), (4, 2), (1, 5)], "par": 37,
#     },
#     {
#         "name": "THE LONG WAY", "tier": "VERY HARD",
#         "hint": "A broken corridor forces a full-board relay run.",
#         "map": ["##.....", "###...#", "#..#...", "...#...", ".......", "##.#..#", "....#.."],
#         "start": (3, 4), "exit": (6, 0), "relays": [(5, 4), (2, 4), (5, 5), (0, 3), (6, 6), (4, 0)], "par": 38,
#     },
#     {
#         "name": "POLARITY WELL", "tier": "EXTREME",
#         "hint": "Three beacons sit near one another, but the route between them is not direct.",
#         "map": [".##....", "#...#..", "###..#.", "..##.##", "...#..#", "....#..", "......."],
#         "start": (0, 3), "exit": (5, 1), "relays": [(4, 5), (6, 4), (4, 4), (3, 1), (6, 6), (5, 0)], "par": 38,
#     },
#     {
#         "name": "SIGNAL SNAKE", "tier": "EXTREME",
#         "hint": "The beacons snake through dead ends. Keep their sequence in view.",
#         "map": ["#....##", "..##..#", "###....", "#.#.#..", ".....#.", "#....##", "......."],
#         "start": (1, 5), "exit": (6, 6), "relays": [(1, 1), (3, 5), (6, 1), (3, 6)], "par": 39,
#     },
#     {
#         "name": "FAR SIDE", "tier": "EXTREME",
#         "hint": "Cross the board twice. The exit is the final stop, not the first.",
#         "map": [".#...#.", "#.#....", "..#.#..", "####.#.", "....##.", ".......", "...#..."],
#         "start": (2, 3), "exit": (5, 2), "relays": [(6, 5), (4, 2), (4, 3), (0, 3), (6, 4)], "par": 39,
#     },
#     {
#         "name": "DARK MATTER", "tier": "EXTREME",
#         "hint": "The lower corridor is a hinge. Use it to redirect the exit between signals.",
#         "map": [".##..##", "..#....", "#...##.", "#.#....", ".#...##", "#......", "...#..."],
#         "start": (2, 6), "exit": (5, 2), "relays": [(6, 6), (2, 3), (6, 4), (3, 1), (6, 1), (4, 2)], "par": 40,
#     },
#     {
#         "name": "FRACTAL PASS", "tier": "EXTREME",
#         "hint": "The route folds back on itself. Do not confuse a familiar corridor for progress.",
#         "map": [".#.....", "...#...", ".##....", ".#.#..#", ".##.###", "....#..", "###...#"],
#         "start": (0, 3), "exit": (3, 5), "relays": [(5, 6), (1, 0), (1, 2), (1, 6), (1, 4)], "par": 40,
#     },
#     {
#         "name": "SLOW COLLAPSE", "tier": "EXTREME",
#         "hint": "Six signals, tight pockets. The right order avoids wasting a full loop.",
#         "map": ["...#.#.", ".##....", "#..#...", ".......", ".....#.", "#..##..", "#....##"],
#         "start": (6, 1), "exit": (5, 1), "relays": [(2, 1), (1, 3), (6, 2), (0, 6), (4, 3), (6, 3)], "par": 41,
#     },
#     {
#         "name": "FALSE HORIZON", "tier": "EXTREME",
#         "hint": "The exit looks close. Ignore it until the last relay is secured.",
#         "map": ["####.##", ".#..#.#", "#......", ".##.#.#", "....#..", "...#...", "...#.#."],
#         "start": (2, 5), "exit": (5, 5), "relays": [(4, 1), (2, 4), (2, 1), (5, 6), (5, 1)], "par": 41,
#     },
#     {
#         "name": "SEVEN GATES", "tier": "NIGHTMARE",
#         "hint": "Signals are scattered across isolated-looking pockets. Find each handoff.",
#         "map": ["#....#.", "#.....#", ".##...#", "..##...", "#..###.", ".#.....", ".....#."],
#         "start": (0, 1), "exit": (1, 2), "relays": [(5, 0), (3, 4), (3, 6), (5, 6), (2, 3), (2, 4)], "par": 42,
#     },
#     {
#         "name": "INVERTED SKY", "tier": "NIGHTMARE",
#         "hint": "The upper lanes cross repeatedly. Collect all six signals in order.",
#         "map": [".....##", ".#.....", "....#..", "#..#.#.", "..#...#", ".....#.", "#....#."],
#         "start": (1, 3), "exit": (0, 0), "relays": [(2, 3), (0, 3), (3, 4), (0, 2), (4, 3), (6, 3)], "par": 42,
#     },
#     {
#         "name": "CLOCKWORK BREAK", "tier": "NIGHTMARE",
#         "hint": "A sequence of relay handoffs crosses the board from edge to edge.",
#         "map": [".......", "....##.", "..#...#", "..##...", "..##...", "##.....", "...##.."],
#         "start": (0, 3), "exit": (3, 5), "relays": [(5, 6), (6, 0), (0, 1), (0, 6), (1, 0), (0, 2)], "par": 43,
#     },
#     {
#         "name": "BLACK CURRENT", "tier": "NIGHTMARE",
#         "hint": "Six signals surround the center. Route through the broken inner ring.",
#         "map": [".#.....", ".......", "..#..#.", "....##.", "...#.#.", ".##....", "....###"],
#         "start": (6, 1), "exit": (5, 3), "relays": [(3, 2), (3, 3), (6, 3), (4, 4), (4, 1), (4, 6)], "par": 44,
#     },
#     {
#         "name": "THE MAZE REMEMBERS", "tier": "NIGHTMARE",
#         "hint": "Some corridors recur from earlier signals. Keep your route and sequence separate.",
#         "map": ["..#.#..", "..#....", "....#.#", "..##.#.", ".....#.", "....#.#", "..#...."],
#         "start": (2, 3), "exit": (4, 2), "relays": [(2, 5), (4, 4), (1, 4), (5, 5), (4, 1)], "par": 44,
#     },
#     {
#         "name": "VOID WALK", "tier": "NIGHTMARE",
#         "hint": "The map has long dead ends. Keep moving between the six relay anchors.",
#         "map": ["....#..", "..#....", ".##..#.", "#......", "...#..#", ".#.....", "#...##."],
#         "start": (5, 5), "exit": (1, 0), "relays": [(2, 0), (0, 2), (2, 4), (0, 3), (6, 6), (3, 5)], "par": 46,
#     },
#     {
#         "name": "RED SHIFT", "tier": "NIGHTMARE",
#         "hint": "The relay chain winds through a compact maze. The portal only opens at the end.",
#         "map": ["....##.", "......#", ".#.....", ".#.####", "..#....", "...##..", ".#....."],
#         "start": (2, 4), "exit": (1, 1), "relays": [(6, 2), (1, 2), (2, 3), (5, 5), (4, 4)], "par": 47,
#     },
#     {
#         "name": "LAST TRANSMISSION", "tier": "NIGHTMARE",
#         "hint": "The exit is near the start, but five signals stand between you and it.",
#         "map": ["#.....#", ".......", ".###..#", ".##....", "..#.#.#", ".##....", ".#.#.#."],
#         "start": (1, 2), "exit": (0, 1), "relays": [(4, 0), (5, 6), (0, 3), (6, 6), (2, 0)], "par": 48,
#     },
#     {
#         "name": "DARK SIDE OF THE GRID", "tier": "IMPOSSIBLE",
#         "hint": "Six beacons and a long circuit. Avoid chasing the exit before the sequence is done.",
#         "map": ["#..###.", ".......", "###....", "#...#..", "....#..", "##.##..", "#..#..#"],
#         "start": (1, 0), "exit": (3, 2), "relays": [(4, 1), (6, 4), (1, 2), (6, 1), (1, 3), (4, 6)], "par": 50,
#     },
#     {
#         "name": "DEEP SPACE", "tier": "IMPOSSIBLE",
#         "hint": "Four carefully placed signals make this board deceptively long.",
#         "map": ["......#", "....#..", "..#.##.", ".#.#...", "...#...", "##..##.", "...##.."],
#         "start": (0, 5), "exit": (6, 0), "relays": [(6, 2), (0, 2), (3, 6), (5, 6)], "par": 52,
#     },
#     {
#         "name": "SINGULARITY", "tier": "IMPOSSIBLE",
#         "hint": "Final approach: clear six signals across the entire board, then meet the exit.",
#         "map": ["#......", "....#..", ".#..##.", "..#...#", "..#..#.", "..##...", "...####"],
#         "start": (3, 0), "exit": (6, 0), "relays": [(3, 3), (2, 6), (4, 3), (3, 1), (0, 5), (5, 6)], "par": 59,
#     },
# ]

# N = 5
# CELL = 92
# GAP = 9
# PAD = 18
# BOARD_SIZE = PAD * 2 + N * CELL + (N - 1) * GAP
# BG = "#090d16"
# PANEL = "#111a29"
# PANEL_2 = "#172337"
# TEXT = "#edf4ff"
# MUTED = "#91a1ba"
# TEAL = "#65f7d1"
# PINK = "#ff68c8"
# PURPLE = "#a58bff"
# BLUE = "#65b8ff"
# GOLD = "#ffd76a"
# ROOM_COLORS = ["#173047", "#1b3540", "#252c49", "#203a36"]

# def make_star_chime(star_count):
#     """Create a short, bright star jingle as an in-memory WAV."""
#     notes = {
#         1: [523.25, 783.99],
#         2: [523.25, 659.25, 783.99],
#         3: [523.25, 659.25, 783.99, 1046.50],
#     }[star_count]
#     rate = 22050
#     samples = []
#     for note_index, frequency in enumerate(notes):
#         duration = 0.12 if note_index < len(notes)-1 else 0.24
#         count = int(rate * duration)
#         for i in range(count):
#             t = i / rate
#             edge = min(1.0, i / (rate * 0.012), (count-i) / (rate * 0.04))
#             tone = math.sin(2*math.pi*frequency*t)
#             overtone = math.sin(2*math.pi*frequency*2*t) * 0.18
#             samples.append(int(24000 * max(0.0, edge) * (tone + overtone)))
#         samples.extend([0] * int(rate * 0.018))
#     payload = struct.pack("<" + "h"*len(samples), *samples)
#     stream = io.BytesIO()
#     with wave.open(stream, "wb") as wav:
#         wav.setnchannels(1)
#         wav.setsampwidth(2)
#         wav.setframerate(rate)
#         wav.writeframes(payload)
#     return stream.getvalue()

# class ShiftRoom:
#     def __init__(self, root):
#         self.root = root
#         root.title("SHIFT//ROOM  |  A corridor-shifting puzzle")
#         root.configure(bg=BG)
#         root.resizable(False, False)
#         self.level_index = 0
#         self.level_page = 0
#         self.unlocked = 0
#         self.completed = set()
#         self.level_stars = {}
#         self.busy = False
#         self.animation = None
#         self.player_motion = None
#         self.moves = 0
#         self.won = False
#         self.relay_progress = 0
#         self.relays = []
#         self.pulse = 0
#         self.message = "READY WHEN YOU ARE."
#         self.message_color = TEAL
#         self.load_level(0)
#         self.build_ui()
#         self.draw_board()
#         self.root.bind("<Up>", lambda _e: self.move(-1, 0))
#         self.root.bind("<Down>", lambda _e: self.move(1, 0))
#         self.root.bind("<Left>", lambda _e: self.move(0, -1))
#         self.root.bind("<Right>", lambda _e: self.move(0, 1))
#         self.root.bind("<w>", lambda _e: self.move(-1, 0))
#         self.root.bind("<s>", lambda _e: self.move(1, 0))
#         self.root.bind("<a>", lambda _e: self.move(0, -1))
#         self.root.bind("<d>", lambda _e: self.move(0, 1))
#         self.root.bind("<r>", lambda _e: self.reset_level())
#         self.root.bind("<Return>", lambda _e: self.next_level())
#         self.animate_idle()

#     def load_level(self, index):
#         self.level_index = index
#         spec = LEVELS[index]
#         self.size = len(spec["map"])
#         self.cell_size = (BOARD_SIZE - 2*PAD - (self.size-1)*GAP) / self.size
#         self.floor = [list(row) for row in spec["map"]]
#         self.tiles = [[(r * 3 + c * 2 + index) % len(ROOM_COLORS)
#                        for c in range(self.size)] for r in range(self.size)]
#         self.player = spec["start"]
#         self.exit = spec["exit"]
#         self.moves = 0
#         self.won = False
#         self.relays = list(spec.get("relays", []))
#         self.relay_progress = 0
#         self.busy = False
#         self.animation = None
#         self.player_motion = None
#         self.star_award = None
#         self.message = spec["hint"].upper()
#         self.message_color = TEAL

#     def build_ui(self):
#         outer = tk.Frame(self.root, bg=BG, padx=24, pady=18)
#         outer.pack()
#         header = tk.Frame(outer, bg=BG)
#         header.pack(fill="x", pady=(0, 15))
#         title = tk.Frame(header, bg=BG)
#         title.pack(side="left")
#         tk.Label(title, text="SHIFT", bg=BG, fg=TEXT,
#                  font=("Consolas", 27, "bold")).pack(side="left")
#         tk.Label(title, text="//ROOM", bg=BG, fg=TEAL,
#                  font=("Consolas", 27, "bold")).pack(side="left")
#         tk.Label(header, text="A CORRIDOR-SHIFTING PUZZLE", bg=BG, fg=MUTED,
#                  font=("Consolas", 10, "bold")).pack(side="right", pady=(16, 0))

#         body = tk.Frame(outer, bg=BG)
#         body.pack()
#         self.canvas = tk.Canvas(body, width=BOARD_SIZE, height=BOARD_SIZE,
#                                 bg=BG, highlightthickness=0)
#         self.canvas.pack(side="left", padx=(0, 20))
#         self.panel = tk.Frame(body, bg=BG, width=310)
#         self.panel.pack(side="left", fill="y")
#         self.panel.pack_propagate(False)

#         self.stage_label = tk.Label(self.panel, text="", bg=BG, fg=TEAL,
#                                     font=("Consolas", 10, "bold"), anchor="w")
#         self.stage_label.pack(fill="x", pady=(2, 5))
#         self.level_title = tk.Label(self.panel, text="", bg=BG, fg=TEXT,
#                                     font=("Consolas", 20, "bold"), anchor="w", wraplength=300)
#         self.level_title.pack(fill="x")

#         stat = tk.Frame(self.panel, bg=PANEL, padx=14, pady=12)
#         stat.pack(fill="x", pady=(15, 12))
#         tk.Label(stat, text="MOVES / PAR", bg=PANEL, fg=MUTED,
#                  font=("Consolas", 9, "bold")).pack(side="left")
#         self.moves_label = tk.Label(stat, text="00", bg=PANEL, fg=TEAL,
#                                     font=("Consolas", 21, "bold"))
#         self.moves_label.pack(side="right")

#         tk.Label(self.panel, text="HOW TO PLAY", bg=BG, fg=PURPLE,
#                  font=("Consolas", 10, "bold"), anchor="w").pack(fill="x", pady=(5, 7))
#         rules = ("Move into an open room. The corridor slides back.\n"
#                  "Walls stay fixed; catch the glowing exit.\n\n"
#                  "Stars: PAR = 3; PAR+1–2 = 2; more = 1.")
#         self.rules_label = tk.Label(self.panel, text=rules, bg=BG, fg=TEXT, justify="left",
#                  font=("Segoe UI", 10), anchor="w", wraplength=300)
#         self.rules_label.pack(fill="x")

#         tk.Label(self.panel, text="LEVEL SELECT", bg=BG, fg=PURPLE,
#                  font=("Consolas", 10, "bold"), anchor="w").pack(fill="x", pady=(20, 8))
#         self.level_canvas = tk.Canvas(self.panel, width=306, height=134,
#                                       bg=BG, highlightthickness=0)
#         self.level_canvas.pack(fill="x")
#         self.level_canvas.bind("<Button-1>", self.pick_level)

#         self.hint_box = tk.Frame(self.panel, bg=PANEL, padx=13, pady=11)
#         self.hint_box.pack(fill="x", pady=(12, 0))
#         tk.Label(self.hint_box, text="CURRENT TRANSMISSION", bg=PANEL,
#                  fg=MUTED, font=("Consolas", 8, "bold"), anchor="w").pack(fill="x")
#         self.hint_label = tk.Label(self.hint_box, text="", bg=PANEL, fg=TEXT,
#                                    font=("Segoe UI", 10), justify="left", anchor="w",
#                                    wraplength=280, height=2)
#         self.hint_label.pack(fill="x", pady=(5, 0))

#         bottom = tk.Frame(self.panel, bg=BG)
#         bottom.pack(fill="x", side="bottom", pady=(12, 0))
#         self.action_button = tk.Button(bottom, text="RESTART   [R]", command=self.reset_level,
#             bg=PANEL_2, fg=TEXT, activebackground="#263957", activeforeground=TEXT,
#             relief="flat", padx=12, pady=9, font=("Consolas", 9, "bold"), cursor="hand2")
#         self.action_button.pack(side="left", fill="x", expand=True, padx=(0, 6))
#         self.next_button = tk.Button(bottom, text="NEXT LEVEL  [ENTER]", command=self.next_level,
#             bg="#164438", fg=TEAL, activebackground="#205946", activeforeground=TEXT,
#             relief="flat", padx=10, pady=9, font=("Consolas", 9, "bold"), cursor="hand2",
#             state="disabled")
#         self.next_button.pack(side="left", fill="x", expand=True)

#         self.status_label = tk.Label(outer, text="", bg=BG, fg=TEAL,
#                                      font=("Consolas", 9, "bold"), anchor="w")
#         self.status_label.pack(fill="x", pady=(10, 0))

#     def cell_xy(self, r, c):
#         pitch = self.cell_size + GAP
#         return PAD + c * pitch, PAD + r * pitch

#     def draw_tile(self, r, c, tile_id, shift=None):
#         x, y = self.cell_xy(r, c)
#         if shift:
#             axis, fixed, lo, hi, direction, progress = (shift[k] for k in
#                 ("axis", "fixed", "lo", "hi", "direction", "progress"))
#             moving = (r == fixed) if axis == "row" else (c == fixed)
#             index = c if axis == "row" else r
#             if moving and lo <= index <= hi:
#                 raw = index + direction * progress
#                 length = hi - lo + 1
#                 positions = [raw]
#                 if raw < lo:
#                     positions.append(raw + length)
#                 elif raw > hi:
#                     positions.append(raw - length)
#                 for pos in positions:
#                     if axis == "row":
#                         px = x + (pos - c) * (self.cell_size + GAP)
#                         py = y
#                     else:
#                         px = x
#                         py = y + (pos - r) * (self.cell_size + GAP)
#                     if lo - 0.9 <= pos <= hi + 0.9:
#                         self.draw_room(px, py, tile_id)
#                 return
#         self.draw_room(x, y, tile_id)

#     def draw_room(self, x, y, tile_id):
#         self.canvas.create_rectangle(x, y, x + self.cell_size, y + self.cell_size,
#             fill=ROOM_COLORS[tile_id], outline="#2e4963", width=1)
#         self.draw_glyph(x, y, tile_id)

#     def draw_glyph(self, x, y, tile_id):
#         # Thin traces, nodes and a moving color tile give the board a sci-fi console look.
#         accent = ["#4a9ac0", "#42aa9b", "#8270c5", "#59a982"][tile_id]
#         cell = self.cell_size
#         cx, cy = x + cell/2, y + cell/2
#         ring = cell * 19 / 92
#         dot = cell * 4 / 92
#         arm = cell * 30 / 92
#         arm_inner = cell * 21 / 92
#         self.canvas.create_oval(cx-ring, cy-ring, cx+ring, cy+ring,
#                                 outline=accent, width=2)
#         self.canvas.create_oval(cx-dot, cy-dot, cx+dot, cy+dot,
#                                 fill=accent, outline="")
#         self.canvas.create_line(cx-arm, cy, cx-arm_inner, cy, fill=accent, width=2)
#         self.canvas.create_line(cx+arm_inner, cy, cx+arm, cy, fill=accent, width=2)
#         self.canvas.create_line(cx, cy-arm, cx, cy-arm_inner, fill=accent, width=2)
#         self.canvas.create_line(cx, cy+arm_inner, cx, cy+arm, fill=accent, width=2)
#         self.canvas.create_text(x+cell*11/92, y+cell*10/92, text=f"{tile_id+1:02}", anchor="nw",
#                                 fill="#7590aa", font=("Consolas", 7, "bold"))

#     def draw_board(self):
#         self.canvas.delete("all")
#         self.canvas.create_rectangle(4, 4, BOARD_SIZE-4, BOARD_SIZE-4,
#                                      fill="#0b1220", outline="#1c2b40", width=2)
#         cell = self.cell_size
#         shift = self.animation if self.animation and self.animation["kind"] == "shift" else None
#         for r in range(self.size):
#             for c in range(self.size):
#                 x, y = self.cell_xy(r, c)
#                 if self.floor[r][c] == "#":
#                     self.canvas.create_rectangle(x, y, x+cell, y+cell,
#                         fill="#101725", outline="#27334a", width=2)
#                     inset = cell * 24 / 92
#                     self.canvas.create_line(x+inset, y+inset, x+cell-inset, y+cell-inset,
#                                             fill="#344057", width=3)
#                     self.canvas.create_line(x+cell-inset, y+inset, x+inset, y+cell-inset,
#                                             fill="#344057", width=3)
#                     dot = cell * 3 / 92
#                     self.canvas.create_oval(x+cell/2-dot, y+cell/2-dot,
#                                             x+cell/2+dot, y+cell/2+dot,
#                                             fill="#58647b", outline="")
#                 else:
#                     self.canvas.create_rectangle(x, y, x+cell, y+cell,
#                         fill="#111b2a", outline="#1e3044", width=1)
#                     tile_id = self.tiles[r][c]
#                     if shift:
#                         if shift["axis"] == "row" and r == shift["fixed"] and shift["lo"] <= c <= shift["hi"]:
#                             tile_id = shift["old_tiles"][r][c]
#                         elif shift["axis"] == "col" and c == shift["fixed"] and shift["lo"] <= r <= shift["hi"]:
#                             tile_id = shift["old_tiles"][r][c]
#                     self.draw_tile(r, c, tile_id, shift)

#         # Keep blockers visually fixed above any room tiles sliding past them.
#         for r in range(self.size):
#             for c in range(self.size):
#                 if self.floor[r][c] == "#":
#                     x, y = self.cell_xy(r, c)
#                     self.canvas.create_rectangle(x, y, x+cell, y+cell,
#                         fill="#101725", outline="#27334a", width=2)
#                     inset = cell * 24 / 92
#                     self.canvas.create_line(x+inset, y+inset, x+cell-inset, y+cell-inset,
#                                             fill="#344057", width=3)
#                     self.canvas.create_line(x+cell-inset, y+inset, x+inset, y+cell-inset,
#                                             fill="#344057", width=3)
#                     dot = cell * 3 / 92
#                     self.canvas.create_oval(x+cell/2-dot, y+cell/2-dot,
#                                             x+cell/2+dot, y+cell/2+dot,
#                                             fill="#58647b", outline="")

#         # Signal relays are anchored to the board and must be visited in order.
#         for relay_index, (rr, rc) in enumerate(self.relays):
#             if relay_index < self.relay_progress:
#                 continue
#             x, y = self.cell_xy(rr, rc)
#             cx, cy = x+cell/2, y+cell/2
#             radius = cell*0.23
#             color = GOLD if relay_index == self.relay_progress else "#ba8a45"
#             self.canvas.create_oval(cx-radius-3, cy-radius-3,
#                                     cx+radius+3, cy+radius+3,
#                                     outline="#5d482e", width=2)
#             self.canvas.create_polygon(cx, cy-radius, cx+radius, cy,
#                 cx, cy+radius, cx-radius, cy, fill="#382e23",
#                 outline=color, width=2)
#             self.canvas.create_text(cx, cy, text=str(relay_index+1),
#                 fill=color, font=("Consolas", max(7, int(cell*0.14)), "bold"))

#         # The start beacon stays where this run began.
#         sr, sc = LEVELS[self.level_index]["start"]
#         sx, sy = self.cell_xy(sr, sc)
#         self.canvas.create_text(sx+cell*10/92, sy+cell-cell*10/92, text="IN",
#             anchor="sw", fill="#d3a9ff", font=("Consolas", 8, "bold"))

#         er, ec = self.exit
#         if shift:
#             axis, fixed, lo, hi, direction, progress = (shift[k] for k in
#                 ("axis", "fixed", "lo", "hi", "direction", "progress"))
#             er, ec = shift["old_exit"]
#             moving = (er == fixed) if axis == "row" else (ec == fixed)
#             along = ec if axis == "row" else er
#             if moving and lo <= along <= hi:
#                 along_pos = along + direction * progress
#                 length = hi - lo + 1
#                 if along_pos < lo:
#                     along_pos += length
#                 elif along_pos > hi:
#                     along_pos -= length
#                 if axis == "row": er, ec = er, along_pos
#                 else: er, ec = along_pos, ec
#         ex, ey = self.cell_xy(er, ec)
#         pulse = 2 + 2 * (0.5 + 0.5 * math.sin(self.pulse)) * cell / 92
#         margin = cell * 20 / 92
#         self.canvas.create_oval(ex+margin-pulse, ey+margin-pulse, ex+cell-margin+pulse,
#                                 ey+cell-margin+pulse, outline="#7548ad", width=3,
#                                 tags=("exit_pulse",))
#         margin = cell * 27 / 92
#         self.canvas.create_oval(ex+margin, ey+margin, ex+cell-margin, ey+cell-margin,
#                                 fill="#281e48", outline=PURPLE, width=3)
#         margin = cell * 37 / 92
#         self.canvas.create_oval(ex+margin, ey+margin, ex+cell-margin, ey+cell-margin,
#                                 fill=PINK, outline="#ffe3f5", width=2)
#         self.canvas.create_text(ex+cell/2, ey+cell*12/92, text="EXIT", fill="#f3d9ff",
#                                 font=("Consolas", 7, "bold"))

#         pr, pc = self.player
#         if self.player_motion:
#             m = self.player_motion
#             t = m["progress"]
#             t = t*t*(3-2*t)
#             pr = m["from"][0] + (m["to"][0]-m["from"][0]) * t
#             pc = m["from"][1] + (m["to"][1]-m["from"][1]) * t
#         px = PAD + pc*(cell+GAP) + cell/2
#         py = PAD + pr*(cell+GAP) + cell/2
#         glow = (4 + 2 * (0.5 + 0.5 * math.sin(self.pulse + 1.2))) * cell / 92
#         avatar = cell * 20 / 92
#         self.canvas.create_oval(px-avatar-glow, py-avatar-glow, px+avatar+glow, py+avatar+glow,
#                                 fill="#18493f", outline="#327d6b", width=2)
#         avatar = cell * 17 / 92
#         self.canvas.create_oval(px-avatar, py-avatar, px+avatar, py+avatar,
#                                 fill=TEAL, outline="#d6fff4", width=2)
#         avatar = cell * 5 / 92
#         self.canvas.create_oval(px-avatar, py-avatar, px+avatar, py+avatar,
#                                 fill="#effffb", outline="")

#         if self.star_award:
#             frame = self.star_award["frame"]
#             earned = self.star_award["count"]
#             left, top = BOARD_SIZE*0.14, BOARD_SIZE*0.36
#             right, bottom = BOARD_SIZE*0.86, BOARD_SIZE*0.65
#             self.canvas.create_rectangle(left+5, top+6, right+5, bottom+6,
#                                          fill="#070b13", outline="")
#             self.canvas.create_rectangle(left, top, right, bottom,
#                                          fill="#111a29", outline=GOLD, width=2)
#             self.canvas.create_text(BOARD_SIZE/2, top+27,
#                                     text=self.star_award["message"],
#                                     fill=GOLD, font=("Consolas", 17, "bold"))
#             diff = self.moves - LEVELS[self.level_index]["par"]
#             score_text = "PAR MET" if diff <= 0 else f"+{diff} MOVES"
#             self.canvas.create_text(BOARD_SIZE/2, top+51,
#                                     text=f"STAGE CLEARED  ·  {score_text}",
#                                     fill=TEXT, font=("Consolas", 9, "bold"))
#             for i, cx in enumerate((BOARD_SIZE/2-74, BOARD_SIZE/2, BOARD_SIZE/2+74)):
#                 elapsed = frame - i*4
#                 if i < earned:
#                     t = max(0.08, min(1.0, elapsed/6))
#                     bounce = 1 + 0.24 * math.sin(t*math.pi) * (1-t)
#                     radius = 23 * t * bounce
#                     fill, outline = GOLD, "#fff1aa"
#                 else:
#                     radius = 16
#                     fill, outline = "#273449", "#58677e"
#                 self.canvas.create_polygon(self.star_points(cx, top+101, radius),
#                     fill=fill, outline=outline, width=2)
#                 if i < earned and 0 <= elapsed <= 6:
#                     halo = radius + 7 + elapsed
#                     self.canvas.create_oval(cx-halo, top+101-halo, cx+halo,
#                         top+101+halo, outline="#d99b41", width=1)

#         spec = LEVELS[self.level_index]
#         tier = f"  ·  {spec['tier']}" if "tier" in spec else ""
#         self.stage_label.config(text=f"STAGE {self.level_index+1:02}  /  {len(LEVELS):02}{tier}")
#         self.level_title.config(text=spec["name"])
#         self.moves_label.config(text=f"{self.moves:02} / {spec['par']:02}")
#         if self.relays:
#             self.rules_label.config(text=(
#                 "Collect numbered beacons in order, then catch the exit.\n\n"
#                 "Stars: PAR = 3; PAR+1–2 = 2; more = 1."))
#             hint = f"BEACONS {self.relay_progress}/{len(self.relays)} · {spec['hint']}"
#         else:
#             self.rules_label.config(text=(
#                 "Move into an open room. The corridor slides back.\n"
#                 "Walls stay fixed; catch the glowing exit.\n\n"
#                 "Stars: PAR = 3; PAR+1–2 = 2; more = 1."))
#             hint = spec["hint"]
#         self.hint_label.config(text=hint)
#         self.status_label.config(text=self.message, fg=self.message_color)
#         self.draw_level_select()

#     def draw_level_select(self):
#         c = self.level_canvas
#         c.delete("all")
#         for slot in range(8):
#             i = self.level_page * 8 + slot
#             col, row = slot % 4, slot // 4
#             x, y = 2 + col*75, 2 + row*49
#             unlocked = i < len(LEVELS) and i <= self.unlocked
#             selected = i == self.level_index
#             completed = i in self.completed
#             fill = "#1d3b3a" if selected else (PANEL_2 if unlocked else "#111723")
#             outline = TEAL if selected else ("#34506b" if unlocked else "#202a39")
#             c.create_rectangle(x, y, x+68, y+40, fill=fill, outline=outline, width=2)
#             label = (("★" * self.level_stars.get(i, 1)) if completed
#                      else (f"{i+1:02}" if unlocked else "· ·")) if i < len(LEVELS) else ""
#             c.create_text(x+34, y+20, text=label,
#                 fill=GOLD if completed else (TEAL if selected else (TEXT if unlocked else "#59667a")),
#                 font=("Consolas", 12, "bold"))
#         pages = (len(LEVELS) + 7) // 8
#         c.create_rectangle(4, 103, 104, 130, fill=PANEL_2,
#                            outline="#34506b", width=1)
#         c.create_text(54, 116, text="‹  PREV", fill=TEXT if self.level_page else "#59667a",
#                       font=("Consolas", 8, "bold"))
#         c.create_text(153, 116, text=f"PAGE {self.level_page+1} / {pages}",
#                       fill=MUTED, font=("Consolas", 8, "bold"))
#         c.create_rectangle(202, 103, 302, 130, fill=PANEL_2,
#                            outline="#34506b", width=1)
#         c.create_text(252, 116, text="NEXT  ›", fill=TEXT if self.level_page+1 < pages else "#59667a",
#                       font=("Consolas", 8, "bold"))

#     def pick_level(self, event):
#         pages = (len(LEVELS) + 7) // 8
#         if event.y >= 100:
#             if event.x < 150 and self.level_page > 0:
#                 self.level_page -= 1
#             elif event.x >= 200 and self.level_page + 1 < pages:
#                 self.level_page += 1
#             self.draw_level_select()
#             return
#         col = max(0, min(3, (event.x-2)//75))
#         row = max(0, min(1, (event.y-2)//49))
#         index = self.level_page * 8 + int(row*4+col)
#         if index <= self.unlocked and index < len(LEVELS) and not self.busy:
#             self.load_level(index)
#             self.message = "STAGE LOADED. FIND THE EXIT."
#             self.message_color = TEAL
#             self.next_button.config(state="disabled", text="NEXT LEVEL  [ENTER]")
#             self.draw_board()

#     def find_segment(self, r, c, dr, dc):
#         if dc:
#             lo = hi = c
#             while lo > 0 and self.floor[r][lo-1] != "#": lo -= 1
#             while hi < self.size-1 and self.floor[r][hi+1] != "#": hi += 1
#             return "row", r, lo, hi
#         lo = hi = r
#         while lo > 0 and self.floor[lo-1][c] != "#": lo -= 1
#         while hi < self.size-1 and self.floor[hi+1][c] != "#": hi += 1
#         return "col", c, lo, hi

#     def move(self, dr, dc):
#         if self.busy or self.won:
#             return
#         r, c = self.player
#         nr, nc = r+dr, c+dc
#         if not (0 <= nr < self.size and 0 <= nc < self.size) or self.floor[nr][nc] == "#":
#             self.message = "WALL BLOCKED THAT MOVE. TRY ANOTHER LANE."
#             self.message_color = PINK
#             self.draw_board()
#             self.root.after(550, self.clear_status)
#             return
#         self.busy = True
#         self.moves += 1
#         self.player_motion = {"from": (r, c), "to": (nr, nc), "progress": 0.0}
#         self.begin_shift((nr, nc), dr, dc)

#     def begin_shift(self, destination, dr, dc):
#         r, c = destination
#         # Move the avatar and the entered corridor together in one animation.
#         direction = -dc if dc else -dr
#         axis, fixed, lo, hi = self.find_segment(r, c, dr, dc)
#         old_tiles = [row[:] for row in self.tiles]
#         line = self.tiles[r][lo:hi+1] if axis == "row" else [self.tiles[i][c] for i in range(lo, hi+1)]
#         old_exit = self.exit
#         new_line = line[-direction:] + line[:-direction]
#         # direction is +1 for right/down and -1 for left/up; list rotation follows it.
#         if axis == "row":
#             self.tiles[r][lo:hi+1] = new_line
#         else:
#             for i, value in enumerate(new_line): self.tiles[lo+i][c] = value
#         er, ec = self.exit
#         if axis == "row" and er == r and lo <= ec <= hi:
#             ec = lo + ((ec-lo+direction) % (hi-lo+1))
#         elif axis == "col" and ec == c and lo <= er <= hi:
#             er = lo + ((er-lo+direction) % (hi-lo+1))
#         self.exit = (er, ec)
#         self.animation = {"kind": "shift", "axis": axis, "fixed": fixed,
#                           "lo": lo, "hi": hi, "direction": direction,
#                           "progress": 0.0, "old_exit": old_exit,
#                           "old_tiles": old_tiles}
#         self.draw_board()
#         self.animate_turn(0)

#     def animate_turn(self, frame):
#         steps = 9
#         if frame <= steps:
#             t = frame / steps
#             progress = t*t*(3-2*t)
#             self.animation["progress"] = progress
#             self.player_motion["progress"] = progress
#             self.draw_board()
#             self.root.after(14, lambda: self.animate_turn(frame+1))
#             return
#         self.player = self.player_motion["to"]
#         self.player_motion = None
#         self.animation = None
#         self.busy = False
#         collected_relay = False
#         if (self.relay_progress < len(self.relays) and
#                 self.player == self.relays[self.relay_progress]):
#             self.relay_progress += 1
#             collected_relay = True
#         if self.player == self.exit and self.relay_progress == len(self.relays):
#             self.won = True
#             self.completed.add(self.level_index)
#             self.unlocked = min(len(LEVELS)-1, max(self.unlocked, self.level_index+1))
#             earned = self.stars_for(self.level_index, self.moves)
#             self.level_stars[self.level_index] = max(
#                 self.level_stars.get(self.level_index, 0), earned)
#             award_message = {3: "EXCELLENT", 2: "GOOD", 1: "TRY BETTER"}[earned]
#             self.star_award = {"count": earned, "frame": 0,
#                                "message": award_message}
#             self.message = f"{award_message}! EXIT CAUGHT."
#             self.message_color = TEAL
#             if self.level_index + 1 < len(LEVELS):
#                 self.next_button.config(state="normal", text="NEXT LEVEL  [ENTER]")
#             else:
#                 self.next_button.config(state="disabled", text="ALL STAGES CLEARED")
#         elif self.relays and self.player == self.exit and self.relay_progress < len(self.relays):
#             remaining = len(self.relays) - self.relay_progress
#             self.message = f"EXIT LOCKED. {remaining} SIGNAL BEACON(S) REMAIN."
#             self.message_color = PINK
#         elif collected_relay:
#             self.message = f"SIGNAL BEACON {self.relay_progress}/{len(self.relays)} SECURED."
#             self.message_color = GOLD
#         else:
#             self.message = "CORRIDOR SHIFTED. WHERE WILL THE EXIT GO NEXT?"
#             self.message_color = BLUE
#         self.draw_board()
#         if self.star_award:
#             self.play_star_sound(self.star_award["count"])
#             self.animate_star_award(0)

#     @staticmethod
#     def stars_for(level_index, moves):
#         par = LEVELS[level_index]["par"]
#         if moves <= par:
#             return 3
#         if moves <= par + 2:
#             return 2
#         return 1

#     def play_star_sound(self, star_count):
#         if winsound is None:
#             try:
#                 self.root.bell()
#             except tk.TclError:
#                 pass
#             return
#         sound_data = make_star_chime(star_count)

#         def play():
#             try:
#                 winsound.PlaySound(sound_data, winsound.SND_MEMORY)
#             except RuntimeError:
#                 try:
#                     winsound.MessageBeep()
#                 except RuntimeError:
#                     pass

#         threading.Thread(target=play, daemon=True).start()

#     @staticmethod
#     def star_points(cx, cy, radius):
#         points = []
#         inner = radius * 0.44
#         for i in range(10):
#             angle = -math.pi/2 + i*math.pi/5
#             r = radius if i % 2 == 0 else inner
#             points.extend((cx + math.cos(angle)*r, cy + math.sin(angle)*r))
#         return points

#     def animate_star_award(self, frame):
#         if not self.star_award:
#             return
#         self.star_award["frame"] = frame
#         self.draw_board()
#         if frame < 18:
#             self.root.after(55, lambda: self.animate_star_award(frame+1))
#         else:
#             self.star_award = None
#             self.draw_board()

#     def clear_status(self):
#         if not self.busy and not self.won:
#             self.message = LEVELS[self.level_index]["hint"].upper()
#             self.message_color = TEAL
#             self.draw_board()

#     def reset_level(self):
#         self.load_level(self.level_index)
#         self.message = "STAGE RESET. TRY A NEW ROUTE."
#         self.message_color = TEAL
#         self.next_button.config(state="disabled", text="NEXT LEVEL  [ENTER]")
#         self.draw_board()

#     def next_level(self):
#         if self.level_index in self.completed and self.level_index+1 < len(LEVELS):
#             self.load_level(self.level_index+1)
#             self.level_page = self.level_index // 8
#             self.message = "NEW STAGE LOADED. YOU'VE GOT THIS."
#             self.message_color = TEAL
#             self.next_button.config(state="disabled", text="NEXT LEVEL  [ENTER]")
#             self.draw_board()

#     def animate_idle(self):
#         self.pulse += 0.19
#         rings = self.canvas.find_withtag("exit_pulse")
#         if rings:
#             coords = self.canvas.coords(rings[0])
#             if len(coords) == 4:
#                 cx = (coords[0] + coords[2]) / 2
#                 cy = (coords[1] + coords[3]) / 2
#                 radius = (self.cell_size * (0.5 - 20/92) +
#                           (2 + 2 * (0.5 + 0.5 * math.sin(self.pulse))) * self.cell_size / 92)
#                 self.canvas.coords(rings[0], cx-radius, cy-radius,
#                                    cx+radius, cy+radius)
#         self.root.after(90, self.animate_idle)

# if __name__ == "__main__":
#     root = tk.Tk()
#     game = ShiftRoom(root)
#     root.mainloop()

# -------------------------------------------------------------------------------------------
# Final Code Up To Date!!!

import math
import io
import struct
import threading
import tkinter as tk
import wave

try:
    import winsound
except ImportError:
    winsound = None

# SHIFT//ROOM — neon corridor puzzler, built with Python's standard library.

LEVELS = [
    {
        "name": "BOOT SEQUENCE", "hint": "Two right steps. Watch the exit slide toward you.",
        "map": ["....."] * 5, "start": (2, 0), "exit": (2, 4), "par": 2,
    },
    {
        "name": "SPLIT DECISION", "hint": "Walls split corridors. Turn around the middle block.",
        "map": ["#....", "..#.#", ".....", "#.#..", ".#..."],
        "start": (2, 4), "exit": (2, 1), "par": 4,
    },
    {
        "name": "CROSS CURRENT", "hint": "Use the vertical lane to pull the exit into reach.",
        "map": [".#...", ".....", "#.#.#", "#.#..", "....."],
        "start": (2, 3), "exit": (3, 4), "par": 7,
    },
    {
        "name": "THE DETOUR", "hint": "A short corridor can sling the exit around a corner.",
        "map": [".....", ".....", ".#.#.", "..#..", "...##"],
        "start": (3, 1), "exit": (3, 4), "par": 8,
    },
    {
        "name": "ECHO CHAMBER", "hint": "Plan two turns ahead. Every move shifts a whole lane.",
        "map": [".....", ".....", "##...", "..#..", "....."],
        "start": (2, 4), "exit": (3, 1), "par": 11,
    },
    {
        "name": "NARROW SIGNAL", "hint": "Read the gaps. The exit can move through crossings.",
        "map": ["#....", "#.#..", "..###", ".#...", "....."],
        "start": (4, 2), "exit": (0, 4), "par": 13,
    },
    {
        "name": "OFFSET ENGINE", "hint": "Several lanes interact. Watch where the portal will land.",
        "map": ["...##", "..#..", ".#..#", "..#..", "#...."],
        "start": (3, 3), "exit": (1, 1), "par": 14,
    },
    {
        "name": "FINAL FLUX", "hint": "The whole board is in play. Think, shift, repeat.",
        "map": ["#....", "..#..", ".#...", ".....", ".#..."],
        "start": (3, 3), "exit": (1, 1), "par": 16,
    },
    {
        "name": "SLOW BURN", "hint": "Long route, narrow timing. Let the corridor do the work.",
        "map": [".....", ".....", "...#.", "..#..", "....#"],
        "start": (1, 0), "exit": (3, 3), "par": 17,
    },
    {
        "name": "DEAD END LOOP", "hint": "Read the wall pattern before committing to a lane.",
        "map": ["....#", "..#..", ".#.#.", "..#..", "#...."],
        "start": (0, 3), "exit": (1, 1), "par": 17,
    },
    {
        "name": "CHAIN REACTION", "hint": "Cross between lanes to redirect the moving exit.",
        "map": [".....", "...#.", ".##..", "....#", "...#."],
        "start": (4, 1), "exit": (2, 3), "par": 18,
    },
    {
        "name": "LASER VAULT", "hint": "The center is pinched shut. Route around the outside.",
        "map": ["#..#.", "....#", ".##..", "..#.#", "....."],
        "start": (4, 4), "exit": (0, 2), "par": 18,
    },
    {
        "name": "SHIFT LOCK", "hint": "The exit is close on the map. The route is the trick.",
        "map": ["....#", "..#..", "...#.", ".#.#.", "#...."],
        "start": (1, 1), "exit": (1, 4), "par": 19,
    },
    {
        "name": "GLASS MAZE", "hint": "Follow the openings, then use their shifts to close the gap.",
        "map": ["#..#.", "#....", ".#.#.", ".....", "#.#.#"],
        "start": (3, 1), "exit": (0, 1), "par": 19,
    },
    {
        "name": "NINE LIVES", "hint": "A tight network. Every turn changes the next choice.",
        "map": ["#....", "#.#..", ".#..#", ".#..#", "...#."],
        "start": (2, 0), "exit": (0, 4), "par": 20,
    },
    {
        "name": "BLACKOUT", "hint": "Keep track of both your position and the exit's lane.",
        "map": ["...#.", ".##.#", "...##", "#....", ".##.."],
        "start": (0, 2), "exit": (4, 3), "par": 20,
    },
    {
        "name": "HOLLOW GRID", "hint": "The crossings are sparse. Each one matters.",
        "map": ["..#..", ".....", "...#.", ".##..", "....#"],
        "start": (3, 4), "exit": (4, 3), "par": 21,
    },
    {
        "name": "SIGNAL HUNT", "hint": "Thread the long corridors without losing the exit.",
        "map": ["....#", "..#..", "#....", "..##.", ".#..."],
        "start": (4, 3), "exit": (1, 0), "par": 21,
    },
    {
        "name": "VIOLET CIRCUIT", "hint": "Plan around the blocked corners and shifting center lanes.",
        "map": [".#...", "....#", ".#...", "..##.", "#...."],
        "start": (3, 0), "exit": (4, 1), "par": 22,
    },
    {
        "name": "SPLIT SECTOR", "hint": "The exit starts far away. Build a route across the grid.",
        "map": ["..#.#", "....#", "#.#..", "....#", ".#..."],
        "start": (4, 4), "exit": (0, 0), "par": 22,
    },
    {
        "name": "DEEP CURRENT", "hint": "Long shifts, tight turns. Keep the whole board in mind.",
        "map": [".....", ".##..", ".##..", "..#..", "#...."],
        "start": (3, 0), "exit": (3, 1), "par": 23,
    },
    {
        "name": "HARD RESET", "hint": "One of the longest routes. Look for the hidden crossing.",
        "map": ["....#", ".##..", ".###.", ".....", "....."],
        "start": (0, 1), "exit": (1, 3), "par": 23,
    },
    {
        "name": "ENDLESS FLUX", "hint": "Expert route. Let each corridor shift set up the next.",
        "map": ["#....", "..##.", ".###.", ".....", "..#.."],
        "start": (0, 2), "exit": (1, 1), "par": 24,
    },
    {
        "name": "ENDLESS FLUX // MIRROR", "hint": "The final board, reflected. Expect a familiar shape to behave differently.",
        "map": ["....#", ".##..", ".###.", ".....", "..#.."],
        "start": (0, 2), "exit": (1, 3), "par": 24,
    },
    {
        "name": "SWITCHBACK RELAY", "tier": "HARD",
        "hint": "Tag the upper beacon first, then use the broken lanes to meet the exit.",
        "map": ["..#.#.", "...#..", "##...#", ".#...#", "...#.#", "...###"],
        "start": (3, 0), "exit": (1, 2), "relays": [(1, 0)], "par": 14,
    },
    {
        "name": "HOLLOW CROSSING", "tier": "HARD",
        "hint": "Two beacons sit in different pockets. The direct route loops away from them.",
        "map": [".#.##.", ".#..#.", "......", "..##..", "..#...", ".##..."],
        "start": (0, 0), "exit": (3, 5), "relays": [(1, 3), (2, 2)], "par": 15,
    },
    {
        "name": "COLD CORNER", "tier": "HARD",
        "hint": "The second signal is behind you. Plan the turn before crossing the center.",
        "map": ["...#..", "#...#.", ".....#", "...#..", "#.#...", ".....#"],
        "start": (2, 1), "exit": (3, 5), "relays": [(1, 2), (5, 1)], "par": 16,
    },
    {
        "name": "TWIN SIGNALS", "tier": "HARD",
        "hint": "Both signals share the same side of the board, but not the same corridor.",
        "map": ["......", ".#.#..", "...#.#", "......", "...#..", ".##.#."],
        "start": (4, 2), "exit": (0, 5), "relays": [(4, 1), (4, 5)], "par": 17,
    },
    {
        "name": "STATIC RUN", "tier": "HARD",
        "hint": "The exit is not the nearest objective. Secure the bottom and upper signals in order.",
        "map": [".##...", "....#.", "..#..#", "...#..", "..##..", "......"],
        "start": (1, 1), "exit": (3, 0), "relays": [(5, 0), (0, 5)], "par": 18,
    },
    {
        "name": "BROKEN LOOP", "tier": "HARD",
        "hint": "This loop has two breaks. Use both to collect the signals and redirect the exit.",
        "map": ["..#..#", "......", "..##..", "....##", ".#....", "..#..."],
        "start": (0, 3), "exit": (4, 4), "relays": [(5, 3), (4, 0)], "par": 19,
    },
    {
        "name": "NARROW HINGE", "tier": "HARDER",
        "hint": "A thin central hinge connects the chambers. Visit both beacons before leaving it.",
        "map": ["#.##.#", ".....#", "#.#.#.", "##..#.", "..#...", "##...."],
        "start": (1, 2), "exit": (3, 5), "relays": [(4, 5), (1, 1)], "par": 20,
    },
    {
        "name": "DEAD ZONE", "tier": "HARDER",
        "hint": "Three signals are hidden across dead-end corridors. Order is critical.",
        "map": ["...#.#", ".#....", ".#....", ".....#", ".#.#..", "..##.."],
        "start": (4, 4), "exit": (5, 5), "relays": [(3, 4), (2, 5), (5, 0)], "par": 21,
    },
    {
        "name": "VECTOR LOCK", "tier": "HARDER",
        "hint": "The exit begins beside you. Ignore it until both relay markers are collected.",
        "map": ["...#..", "#....#", "#.#...", "##.#..", "....#.", ".##..."],
        "start": (2, 4), "exit": (2, 3), "relays": [(4, 3), (0, 2)], "par": 22,
    },
    {
        "name": "SPLIT CURRENT", "tier": "HARDER",
        "hint": "The lower crossing is a decoy. Carry each signal through the staggered gaps.",
        "map": ["....##", ".#...#", ".##...", "...#.#", "....##", "###..#"],
        "start": (4, 0), "exit": (3, 1), "relays": [(3, 4), (0, 3)], "par": 23,
    },
    {
        "name": "FALSE EXIT", "tier": "HARDER",
        "hint": "The route crosses the board twice. Collect the upper and lower beacons in order.",
        "map": ["#.#...", "......", "...#.#", "....##", ".####.", "....##"],
        "start": (3, 1), "exit": (2, 4), "relays": [(0, 1), (5, 3)], "par": 24,
    },
    {
        "name": "RUST MAZE", "tier": "HARDER",
        "hint": "Three relays force you to change direction between the side rooms.",
        "map": ["...##.", "......", "..#...", "##...#", "....#.", ".#...."],
        "start": (2, 4), "exit": (1, 3), "relays": [(5, 5), (0, 0), (4, 2)], "par": 25,
    },
    {
        "name": "PINCH POINT", "tier": "HARDER",
        "hint": "Collect the three signals around the center before attempting the exit.",
        "map": [".#.#.#", "#....#", "#..#..", "#.#.##", "......", "......"],
        "start": (5, 1), "exit": (1, 1), "relays": [(3, 3), (2, 5), (4, 2)], "par": 26,
    },
    {
        "name": "RIFT CHAMBER", "tier": "HARDER",
        "hint": "Four beacons, four distinct pockets. Use each opening to carry the exit onward.",
        "map": ["....##", "#.##.#", "...#.#", "....#.", "#.#...", "#.#.#."],
        "start": (1, 1), "exit": (4, 4), "relays": [(0, 1), (4, 5), (2, 1), (0, 0)], "par": 27,
    },
    {
        "name": "OFF AXIS", "tier": "VERY HARD",
        "hint": "A four-beacon route bends around the blocked corners. Do not follow one row for long.",
        "map": ["#....#", "#...#.", "#.#...", "..#...", "..#.#.", "....#."],
        "start": (5, 2), "exit": (0, 4), "relays": [(0, 2), (5, 0), (4, 5), (1, 3)], "par": 28,
    },
    {
        "name": "BLACK ROUTE", "tier": "VERY HARD",
        "hint": "Four signals lie along a route that doubles back through the middle.",
        "map": ["....##", "....##", "#..#..", ".#....", "......", "#..#.."],
        "start": (4, 2), "exit": (1, 1), "relays": [(2, 5), (1, 2), (5, 5), (1, 0)], "par": 29,
    },
    {
        "name": "GLASS CIRCUIT", "tier": "VERY HARD",
        "hint": "The exit is far across the board. Visit four relays without getting pulled into a loop.",
        "map": ["..#.#.", "....#.", "..#...", "..#.#.", "...##.", ".#...#"],
        "start": (2, 0), "exit": (0, 5), "relays": [(1, 2), (4, 5), (4, 0), (1, 1)], "par": 30,
    },
    {
        "name": "LAST CROSSING", "tier": "VERY HARD",
        "hint": "This 32-move route cuts through several narrow handoffs. Keep the beacon order straight.",
        "map": [".#....", "....##", ".#..#.", ".##...", ".#.#..", ".#####"],
        "start": (0, 0), "exit": (3, 4), "relays": [(0, 3), (3, 0), (1, 3), (4, 0)], "par": 32,
    },
    {
        "name": "UNSTABLE LOOP", "tier": "HARDEST",
        "hint": "Three signals are hidden in separate sections. The center passage is easy to miss.",
        "map": [".#.###", "#..#.#", "..##.#", ".##...", ".#..##", ".....#"],
        "start": (1, 4), "exit": (5, 4), "relays": [(4, 0), (2, 4), (2, 1)], "par": 33,
    },
    {
        "name": "TRAP SIGNAL", "tier": "HARDEST",
        "hint": "Four numbered signals sit beside tempting dead ends. Take them in order.",
        "map": ["#.#.##", "#.....", "..#...", ".#..##", ".#..#.", ".#...."],
        "start": (1, 2), "exit": (4, 0), "relays": [(4, 2), (5, 4), (1, 5), (5, 5)], "par": 34,
    },
    {
        "name": "DOUBLE BACK", "tier": "HARDEST",
        "hint": "Four ordered relays force two full reversals before the exit can be reached.",
        "map": ["#..##.", "..###.", "...#..", "....#.", "..#...", ".##.#."],
        "start": (1, 1), "exit": (2, 1), "relays": [(3, 2), (2, 5), (3, 0), (2, 4)], "par": 35,
    },
    {
        "name": "MIRROR TRAP", "tier": "HARDEST",
        "hint": "Four relays cross the map twice. The mirrored lanes do not behave the same.",
        "map": ["##....", "..#..#", "...#..", "..#...", ".##...", "....##"],
        "start": (3, 4), "exit": (4, 0), "relays": [(3, 1), (1, 1), (0, 5), (2, 4)], "par": 36,
    },
    {
        "name": "BURNING CIRCUIT", "tier": "HARDEST",
        "hint": "Three relays and multiple dead ends. Plan the exit approach before the last handoff.",
        "map": [".###..", ".#....", "..###.", "#.#.#.", "#.#...", "....#."],
        "start": (2, 0), "exit": (1, 2), "relays": [(1, 3), (5, 3), (2, 1)], "par": 37,
    },
    {
        "name": "ZERO ESCAPE", "tier": "HARDEST",
        "hint": "Final 6×6 challenge. Secure three signals through the broken grid, then catch the exit.",
        "map": ["..##.#", "..#.##", "#...#.", "...#..", ".#.#..", "#....."],
        "start": (5, 2), "exit": (1, 0), "relays": [(3, 4), (0, 1), (2, 5)], "par": 38,
    },
    {
        "name": 'RUSTED ORBIT', "tier": 'VERY HARD',
        "hint": 'Secure all 9 numbered beacons in order. The portal unlocks only after the final handoff.',
        "map": ['.##....', '##.#...', '.#...#.', '...#...', '.......', '.#.#...', '#...###'],
        "start": (1, 4), "exit": (1, 2),
        "relays": [(5, 0), (0, 5), (2, 2), (5, 6), (0, 6), (5, 2), (5, 5), (1, 5), (4, 6)], "par": 59,
    },
    {
        "name": 'COLD START', "tier": 'VERY HARD',
        "hint": 'Secure all 9 numbered beacons in order. The portal unlocks only after the final handoff.',
        "map": ['.#.#...', '.#.#...', '...#.#.', '..#....', '.......', '##...#.', '.#.#...'],
        "start": (1, 0), "exit": (6, 2),
        "relays": [(1, 6), (4, 0), (3, 1), (6, 4), (2, 2), (4, 6), (1, 2), (4, 4), (6, 6)], "par": 68,
    },
    {
        "name": 'SLOW COLLAPSE', "tier": 'VERY HARD',
        "hint": 'Secure all 11 numbered beacons in order. The portal unlocks only after the final handoff.',
        "map": ['...#.#.', '.##....', '#..#...', '.......', '.....#.', '#..##..', '#....##'],
        "start": (6, 1), "exit": (5, 1),
        "relays": [(3, 1), (0, 4), (5, 5), (6, 4), (4, 2), (1, 6), (4, 4), (2, 1), (0, 6), (1, 3), (4, 1)], "par": 70,
    },
    {
        "name": 'DARK MATTER', "tier": 'VERY HARD',
        "hint": 'Secure all 11 numbered beacons in order. The portal unlocks only after the final handoff.',
        "map": ['.##..##', '..#....', '#...##.', '#.#....', '.#...##', '#......', '...#...'],
        "start": (2, 6), "exit": (5, 2),
        "relays": [(0, 0), (5, 5), (5, 1), (6, 1), (1, 4), (6, 2), (2, 3), (1, 5), (6, 5), (6, 0), (2, 2)], "par": 73,
    },
    {
        "name": 'THE LONG WAY', "tier": 'VERY HARD',
        "hint": 'Secure all 9 numbered beacons in order. The portal unlocks only after the final handoff.',
        "map": ['##.....', '###...#', '#..#...', '...#...', '.......', '##.#..#', '....#..'],
        "start": (3, 4), "exit": (6, 0),
        "relays": [(0, 6), (5, 2), (3, 6), (6, 3), (2, 6), (3, 1), (3, 0), (6, 6), (0, 2)], "par": 76,
    },
    {
        "name": 'PRISM ARRAY', "tier": 'VERY HARD',
        "hint": 'Secure all 9 numbered beacons in order. The portal unlocks only after the final handoff.',
        "map": ['##.....', '.###...', '#...#.#', '#.#.#.#', '.#.....', '...#.#.', '.....#.'],
        "start": (3, 5), "exit": (4, 2),
        "relays": [(4, 0), (0, 6), (6, 6), (2, 3), (4, 6), (3, 1), (6, 2), (0, 3), (5, 4)], "par": 78,
    },
    {
        "name": 'FAR SIDE', "tier": 'EXTREME',
        "hint": 'Secure all 11 numbered beacons in order. The portal unlocks only after the final handoff.',
        "map": ['.#...#.', '#.#....', '..#.#..', '####.#.', '....##.', '.......', '...#...'],
        "start": (2, 3), "exit": (5, 2),
        "relays": [(6, 4), (1, 4), (1, 6), (6, 0), (5, 5), (4, 2), (5, 4), (6, 6), (2, 5), (6, 1), (0, 2)], "par": 81,
    },
    {
        "name": 'SIGNAL SNAKE', "tier": 'EXTREME',
        "hint": 'Secure all 11 numbered beacons in order. The portal unlocks only after the final handoff.',
        "map": ['#....##', '..##..#', '###....', '#.#.#..', '.....#.', '#....##', '.......'],
        "start": (1, 5), "exit": (6, 6),
        "relays": [(5, 2), (0, 2), (4, 6), (5, 4), (6, 2), (6, 5), (0, 4), (6, 1), (1, 0), (2, 6), (3, 1)], "par": 88,
    },
    {
        "name": 'FIRST CONTACT', "tier": 'EXTREME',
        "hint": 'Secure all 9 numbered beacons in order. The portal unlocks only after the final handoff.',
        "map": ['.#....#', '..#....', '#.##..#', '..##..#', '.#.#.#.', '.#....#', '...#...'],
        "start": (1, 6), "exit": (0, 4),
        "relays": [(2, 1), (1, 3), (0, 0), (3, 1), (4, 2), (3, 5), (0, 5), (1, 1), (3, 0)], "par": 96,
    },
    {
        "name": 'BEACON ZERO', "tier": 'EXTREME',
        "hint": 'Secure all 9 numbered beacons in order. The portal unlocks only after the final handoff.',
        "map": ['.....##', '##...##', '...#.#.', '...#.#.', '.##....', '..##.##', '..#....'],
        "start": (5, 4), "exit": (6, 4),
        "relays": [(6, 1), (3, 1), (6, 3), (2, 1), (2, 4), (6, 0), (6, 5), (5, 1), (0, 0)], "par": 101,
    },
    {
        "name": 'FALSE HORIZON', "tier": 'EXTREME',
        "hint": 'Secure all 13 numbered beacons in order. The portal unlocks only after the final handoff.',
        "map": ['####.##', '.#..#.#', '#......', '.##.#.#', '....#..', '...#...', '...#.#.'],
        "start": (2, 5), "exit": (5, 5),
        "relays": [(5, 6), (5, 2), (4, 2), (4, 3), (3, 3), (6, 0), (2, 6), (6, 1), (5, 4), (4, 0), (6, 4), (5, 0), (2, 2)], "par": 101,
    },
    {
        "name": 'INVERTED SKY', "tier": 'EXTREME',
        "hint": 'Secure all 13 numbered beacons in order. The portal unlocks only after the final handoff.',
        "map": ['.....##', '.#.....', '....#..', '#..#.#.', '..#...#', '.....#.', '#....#.'],
        "start": (1, 3), "exit": (0, 0),
        "relays": [(4, 3), (2, 2), (5, 4), (0, 3), (4, 1), (0, 1), (5, 3), (2, 6), (6, 1), (1, 2), (3, 6), (2, 0), (0, 2)], "par": 102,
    },
    {
        "name": 'BLACK CURRENT', "tier": 'NIGHTMARE',
        "hint": 'Secure all 13 numbered beacons in order. The portal unlocks only after the final handoff.',
        "map": ['.#.....', '.......', '..#..#.', '....##.', '...#.#.', '.##....', '....###'],
        "start": (6, 1), "exit": (5, 3),
        "relays": [(2, 6), (4, 1), (1, 0), (4, 4), (2, 3), (5, 5), (0, 6), (1, 3), (6, 3), (3, 6), (0, 0), (1, 6), (1, 1)], "par": 103,
    },
    {
        "name": 'THE MAZE REMEMBERS', "tier": 'NIGHTMARE',
        "hint": 'Secure all 13 numbered beacons in order. The portal unlocks only after the final handoff.',
        "map": ['..#.#..', '..#....', '....#.#', '..##.#.', '.....#.', '....#.#', '..#....'],
        "start": (2, 3), "exit": (4, 2),
        "relays": [(6, 5), (5, 0), (0, 5), (2, 5), (4, 3), (4, 4), (6, 1), (0, 6), (5, 5), (1, 0), (3, 1), (1, 5), (6, 4)], "par": 104,
    },
    {
        "name": 'CLOCKWORK BREAK', "tier": 'NIGHTMARE',
        "hint": 'Secure all 13 numbered beacons in order. The portal unlocks only after the final handoff.',
        "map": ['.......', '....##.', '..#...#', '..##...', '..##...', '##.....', '...##..'],
        "start": (0, 3), "exit": (3, 5),
        "relays": [(3, 4), (6, 0), (4, 6), (1, 1), (0, 5), (6, 5), (6, 1), (4, 0), (3, 6), (6, 2), (3, 0), (1, 2), (5, 3)], "par": 105,
    },
    {
        "name": 'DARK SIDE OF THE GRID', "tier": 'NIGHTMARE',
        "hint": 'Secure all 15 numbered beacons in order. The portal unlocks only after the final handoff.',
        "map": ['#..###.', '.......', '###....', '#...#..', '....#..', '##.##..', '#..#..#'],
        "start": (1, 0), "exit": (3, 2),
        "relays": [(5, 5), (0, 2), (3, 6), (4, 6), (0, 1), (4, 2), (1, 5), (6, 4), (6, 1), (1, 2), (3, 5), (1, 6), (4, 0), (0, 6), (5, 2)], "par": 110,
    },
    {
        "name": 'LAST TRANSMISSION', "tier": 'NIGHTMARE',
        "hint": 'Secure all 15 numbered beacons in order. The portal unlocks only after the final handoff.',
        "map": ['#.....#', '.......', '.###..#', '.##....', '..#.#.#', '.##....', '.#.#.#.'],
        "start": (1, 2), "exit": (0, 1),
        "relays": [(4, 1), (6, 4), (6, 0), (3, 3), (5, 6), (0, 2), (0, 4), (5, 4), (4, 3), (5, 3), (1, 4), (4, 0), (0, 5), (6, 6), (0, 3)], "par": 112,
    },
    {
        "name": 'SEVEN GATES', "tier": 'NIGHTMARE',
        "hint": 'Secure all 13 numbered beacons in order. The portal unlocks only after the final handoff.',
        "map": ['#....#.', '#.....#', '.##...#', '..##...', '#..###.', '.#.....', '.....#.'],
        "start": (0, 1), "exit": (1, 2),
        "relays": [(5, 2), (0, 4), (4, 2), (6, 4), (3, 4), (3, 0), (5, 6), (2, 3), (5, 3), (2, 0), (3, 5), (5, 4), (1, 1)], "par": 117,
    },
    {
        "name": 'FRACTAL PASS', "tier": 'IMPOSSIBLE',
        "hint": 'Secure all 11 numbered beacons in order. The portal unlocks only after the final handoff.',
        "map": ['.#.....', '...#...', '.##....', '.#.#..#', '.##.###', '....#..', '###...#'],
        "start": (0, 3), "exit": (3, 5),
        "relays": [(1, 6), (2, 5), (5, 6), (1, 5), (4, 0), (5, 1), (1, 2), (5, 5), (3, 0), (0, 6), (4, 3)], "par": 120,
    },
    {
        "name": 'POLARITY WELL', "tier": 'IMPOSSIBLE',
        "hint": 'Secure all 11 numbered beacons in order. The portal unlocks only after the final handoff.',
        "map": ['.##....', '#...#..', '###..#.', '..##.##', '...#..#', '....#..', '.......'],
        "start": (0, 3), "exit": (5, 1),
        "relays": [(3, 0), (5, 0), (6, 5), (2, 6), (4, 0), (1, 1), (4, 1), (3, 1), (6, 4), (6, 1), (1, 5)], "par": 123,
    },
    {
        "name": 'VOID WALK', "tier": 'IMPOSSIBLE',
        "hint": 'Secure all 15 numbered beacons in order. The portal unlocks only after the final handoff.',
        "map": ['....#..', '..#....', '.##..#.', '#......', '...#..#', '.#.....', '#...##.'],
        "start": (5, 5), "exit": (1, 0),
        "relays": [(0, 0), (2, 6), (3, 1), (2, 4), (2, 3), (5, 0), (0, 1), (6, 1), (6, 6), (5, 2), (2, 0), (4, 1), (0, 6), (1, 1), (4, 2)], "par": 124,
    },
    {
        "name": 'SINGULARITY', "tier": 'IMPOSSIBLE',
        "hint": 'Secure all 15 numbered beacons in order. The portal unlocks only after the final handoff.',
        "map": ['#......', '....#..', '.#..##.', '..#...#', '..#..#.', '..##...', '...####'],
        "start": (3, 0), "exit": (6, 0),
        "relays": [(4, 6), (2, 2), (6, 1), (2, 6), (5, 0), (1, 5), (6, 2), (3, 3), (5, 6), (0, 4), (0, 5), (3, 4), (2, 3), (5, 5), (5, 1)], "par": 137,
    },
    {
        "name": 'RED SHIFT', "tier": 'IMPOSSIBLE',
        "hint": 'Secure all 15 numbered beacons in order. The portal unlocks only after the final handoff.',
        "map": ['....##.', '......#', '.#.....', '.#.####', '..#....', '...##..', '.#.....'],
        "start": (2, 4), "exit": (1, 1),
        "relays": [(0, 3), (2, 3), (1, 2), (6, 0), (5, 1), (4, 5), (1, 5), (5, 6), (0, 0), (4, 4), (4, 0), (4, 3), (0, 1), (6, 2), (2, 5)], "par": 143,
    },
    {
        "name": 'DEEP SPACE', "tier": 'IMPOSSIBLE',
        "hint": 'Secure all 15 numbered beacons in order. The portal unlocks only after the final handoff.',
        "map": ['......#', '....#..', '..#.##.', '.#.#...', '...#...', '##..##.', '...##..'],
        "start": (0, 5), "exit": (6, 0),
        "relays": [(1, 1), (6, 1), (3, 4), (4, 4), (6, 6), (4, 2), (2, 6), (2, 1), (3, 5), (4, 0), (6, 5), (4, 6), (5, 2), (3, 6), (1, 2)], "par": 176,
    },
]

N = 5
CELL = 92
GAP = 9
PAD = 18
BOARD_SIZE = PAD * 2 + N * CELL + (N - 1) * GAP
BG = "#090d16"
PANEL = "#111a29"
PANEL_2 = "#172337"
TEXT = "#edf4ff"
MUTED = "#91a1ba"
TEAL = "#65f7d1"
PINK = "#ff68c8"
PURPLE = "#a58bff"
BLUE = "#65b8ff"
GOLD = "#ffd76a"
ROOM_COLORS = ["#173047", "#1b3540", "#252c49", "#203a36"]

def make_star_chime(star_count):
    """Create a short, bright star jingle as an in-memory WAV."""
    notes = {
        1: [523.25, 783.99],
        2: [523.25, 659.25, 783.99],
        3: [523.25, 659.25, 783.99, 1046.50],
    }[star_count]
    rate = 22050
    samples = []
    for note_index, frequency in enumerate(notes):
        duration = 0.12 if note_index < len(notes)-1 else 0.24
        count = int(rate * duration)
        for i in range(count):
            t = i / rate
            edge = min(1.0, i / (rate * 0.012), (count-i) / (rate * 0.04))
            tone = math.sin(2*math.pi*frequency*t)
            overtone = math.sin(2*math.pi*frequency*2*t) * 0.18
            samples.append(int(24000 * max(0.0, edge) * (tone + overtone)))
        samples.extend([0] * int(rate * 0.018))
    payload = struct.pack("<" + "h"*len(samples), *samples)
    stream = io.BytesIO()
    with wave.open(stream, "wb") as wav:
        wav.setnchannels(1)
        wav.setsampwidth(2)
        wav.setframerate(rate)
        wav.writeframes(payload)
    return stream.getvalue()

class ShiftRoom:
    def __init__(self, root):
        self.root = root
        root.title("SHIFT//ROOM  |  A corridor-shifting puzzle")
        root.configure(bg=BG)
        root.resizable(False, False)
        self.level_index = 0
        self.level_page = 0
        self.unlocked = 0
        self.completed = set()
        self.level_stars = {}
        self.busy = False
        self.animation = None
        self.player_motion = None
        self.moves = 0
        self.won = False
        self.relay_progress = 0
        self.relays = []
        self.pulse = 0
        self.message = "READY WHEN YOU ARE."
        self.message_color = TEAL
        self.load_level(0)
        self.build_ui()
        self.draw_board()
        self.root.bind("<Up>", lambda _e: self.move(-1, 0))
        self.root.bind("<Down>", lambda _e: self.move(1, 0))
        self.root.bind("<Left>", lambda _e: self.move(0, -1))
        self.root.bind("<Right>", lambda _e: self.move(0, 1))
        self.root.bind("<w>", lambda _e: self.move(-1, 0))
        self.root.bind("<s>", lambda _e: self.move(1, 0))
        self.root.bind("<a>", lambda _e: self.move(0, -1))
        self.root.bind("<d>", lambda _e: self.move(0, 1))
        self.root.bind("<r>", lambda _e: self.reset_level())
        self.root.bind("<Return>", lambda _e: self.next_level())
        self.animate_idle()

    def load_level(self, index):
        self.level_index = index
        spec = LEVELS[index]
        self.size = len(spec["map"])
        self.cell_size = (BOARD_SIZE - 2*PAD - (self.size-1)*GAP) / self.size
        self.floor = [list(row) for row in spec["map"]]
        self.tiles = [[(r * 3 + c * 2 + index) % len(ROOM_COLORS)
                       for c in range(self.size)] for r in range(self.size)]
        self.player = spec["start"]
        self.exit = spec["exit"]
        self.moves = 0
        self.won = False
        self.relays = list(spec.get("relays", []))
        self.relay_progress = 0
        self.busy = False
        self.animation = None
        self.player_motion = None
        self.star_award = None
        self.message = spec["hint"].upper()
        self.message_color = TEAL

    def build_ui(self):
        outer = tk.Frame(self.root, bg=BG, padx=24, pady=18)
        outer.pack()
        header = tk.Frame(outer, bg=BG)
        header.pack(fill="x", pady=(0, 15))
        title = tk.Frame(header, bg=BG)
        title.pack(side="left")
        tk.Label(title, text="SHIFT", bg=BG, fg=TEXT,
                 font=("Consolas", 27, "bold")).pack(side="left")
        tk.Label(title, text="//ROOM", bg=BG, fg=TEAL,
                 font=("Consolas", 27, "bold")).pack(side="left")
        tk.Label(header, text="A CORRIDOR-SHIFTING PUZZLE", bg=BG, fg=MUTED,
                 font=("Consolas", 10, "bold")).pack(side="right", pady=(16, 0))

        body = tk.Frame(outer, bg=BG)
        body.pack()
        self.canvas = tk.Canvas(body, width=BOARD_SIZE, height=BOARD_SIZE,
                                bg=BG, highlightthickness=0)
        self.canvas.pack(side="left", padx=(0, 20))
        self.panel = tk.Frame(body, bg=BG, width=310)
        self.panel.pack(side="left", fill="y")
        self.panel.pack_propagate(False)

        self.stage_label = tk.Label(self.panel, text="", bg=BG, fg=TEAL,
                                    font=("Consolas", 10, "bold"), anchor="w")
        self.stage_label.pack(fill="x", pady=(2, 5))
        self.level_title = tk.Label(self.panel, text="", bg=BG, fg=TEXT,
                                    font=("Consolas", 20, "bold"), anchor="w", wraplength=300)
        self.level_title.pack(fill="x")

        stat = tk.Frame(self.panel, bg=PANEL, padx=14, pady=12)
        stat.pack(fill="x", pady=(15, 12))
        tk.Label(stat, text="MOVES / PAR", bg=PANEL, fg=MUTED,
                 font=("Consolas", 9, "bold")).pack(side="left")
        self.moves_label = tk.Label(stat, text="00", bg=PANEL, fg=TEAL,
                                    font=("Consolas", 21, "bold"))
        self.moves_label.pack(side="right")

        tk.Label(self.panel, text="HOW TO PLAY", bg=BG, fg=PURPLE,
                 font=("Consolas", 10, "bold"), anchor="w").pack(fill="x", pady=(5, 7))
        rules = ("Move into an open room. The corridor slides back.\n"
                 "Walls stay fixed; catch the glowing exit.\n\n"
                 "Stars: PAR = 3; PAR+1–2 = 2; more = 1.")
        self.rules_label = tk.Label(self.panel, text=rules, bg=BG, fg=TEXT, justify="left",
                 font=("Segoe UI", 10), anchor="w", wraplength=300)
        self.rules_label.pack(fill="x")

        tk.Label(self.panel, text="LEVEL SELECT", bg=BG, fg=PURPLE,
                 font=("Consolas", 10, "bold"), anchor="w").pack(fill="x", pady=(20, 8))
        self.level_canvas = tk.Canvas(self.panel, width=306, height=134,
                                      bg=BG, highlightthickness=0)
        self.level_canvas.pack(fill="x")
        self.level_canvas.bind("<Button-1>", self.pick_level)

        self.hint_box = tk.Frame(self.panel, bg=PANEL, padx=13, pady=11)
        self.hint_box.pack(fill="x", pady=(12, 0))
        tk.Label(self.hint_box, text="CURRENT TRANSMISSION", bg=PANEL,
                 fg=MUTED, font=("Consolas", 8, "bold"), anchor="w").pack(fill="x")
        self.hint_label = tk.Label(self.hint_box, text="", bg=PANEL, fg=TEXT,
                                   font=("Segoe UI", 10), justify="left", anchor="w",
                                   wraplength=280, height=2)
        self.hint_label.pack(fill="x", pady=(5, 0))

        bottom = tk.Frame(self.panel, bg=BG)
        bottom.pack(fill="x", side="bottom", pady=(12, 0))
        self.action_button = tk.Button(bottom, text="RESTART   [R]", command=self.reset_level,
            bg=PANEL_2, fg=TEXT, activebackground="#263957", activeforeground=TEXT,
            relief="flat", padx=12, pady=9, font=("Consolas", 9, "bold"), cursor="hand2")
        self.action_button.pack(side="left", fill="x", expand=True, padx=(0, 6))
        self.next_button = tk.Button(bottom, text="NEXT LEVEL  [ENTER]", command=self.next_level,
            bg="#164438", fg=TEAL, activebackground="#205946", activeforeground=TEXT,
            relief="flat", padx=10, pady=9, font=("Consolas", 9, "bold"), cursor="hand2",
            state="disabled")
        self.next_button.pack(side="left", fill="x", expand=True)

        self.status_label = tk.Label(outer, text="", bg=BG, fg=TEAL,
                                     font=("Consolas", 9, "bold"), anchor="w")
        self.status_label.pack(fill="x", pady=(10, 0))

    def cell_xy(self, r, c):
        pitch = self.cell_size + GAP
        return PAD + c * pitch, PAD + r * pitch

    def draw_tile(self, r, c, tile_id, shift=None):
        x, y = self.cell_xy(r, c)
        if shift:
            axis, fixed, lo, hi, direction, progress = (shift[k] for k in
                ("axis", "fixed", "lo", "hi", "direction", "progress"))
            moving = (r == fixed) if axis == "row" else (c == fixed)
            index = c if axis == "row" else r
            if moving and lo <= index <= hi:
                raw = index + direction * progress
                length = hi - lo + 1
                positions = [raw]
                if raw < lo:
                    positions.append(raw + length)
                elif raw > hi:
                    positions.append(raw - length)
                for pos in positions:
                    if axis == "row":
                        px = x + (pos - c) * (self.cell_size + GAP)
                        py = y
                    else:
                        px = x
                        py = y + (pos - r) * (self.cell_size + GAP)
                    if lo - 0.9 <= pos <= hi + 0.9:
                        self.draw_room(px, py, tile_id)
                return
        self.draw_room(x, y, tile_id)

    def draw_room(self, x, y, tile_id):
        self.canvas.create_rectangle(x, y, x + self.cell_size, y + self.cell_size,
            fill=ROOM_COLORS[tile_id], outline="#2e4963", width=1)
        self.draw_glyph(x, y, tile_id)

    def draw_glyph(self, x, y, tile_id):
        # Thin traces, nodes and a moving color tile give the board a sci-fi console look.
        accent = ["#4a9ac0", "#42aa9b", "#8270c5", "#59a982"][tile_id]
        cell = self.cell_size
        cx, cy = x + cell/2, y + cell/2
        ring = cell * 19 / 92
        dot = cell * 4 / 92
        arm = cell * 30 / 92
        arm_inner = cell * 21 / 92
        self.canvas.create_oval(cx-ring, cy-ring, cx+ring, cy+ring,
                                outline=accent, width=2)
        self.canvas.create_oval(cx-dot, cy-dot, cx+dot, cy+dot,
                                fill=accent, outline="")
        self.canvas.create_line(cx-arm, cy, cx-arm_inner, cy, fill=accent, width=2)
        self.canvas.create_line(cx+arm_inner, cy, cx+arm, cy, fill=accent, width=2)
        self.canvas.create_line(cx, cy-arm, cx, cy-arm_inner, fill=accent, width=2)
        self.canvas.create_line(cx, cy+arm_inner, cx, cy+arm, fill=accent, width=2)
        self.canvas.create_text(x+cell*11/92, y+cell*10/92, text=f"{tile_id+1:02}", anchor="nw",
                                fill="#7590aa", font=("Consolas", 7, "bold"))

    def draw_board(self):
        self.canvas.delete("all")
        self.canvas.create_rectangle(4, 4, BOARD_SIZE-4, BOARD_SIZE-4,
                                     fill="#0b1220", outline="#1c2b40", width=2)
        cell = self.cell_size
        shift = self.animation if self.animation and self.animation["kind"] == "shift" else None
        for r in range(self.size):
            for c in range(self.size):
                x, y = self.cell_xy(r, c)
                if self.floor[r][c] == "#":
                    self.canvas.create_rectangle(x, y, x+cell, y+cell,
                        fill="#101725", outline="#27334a", width=2)
                    inset = cell * 24 / 92
                    self.canvas.create_line(x+inset, y+inset, x+cell-inset, y+cell-inset,
                                            fill="#344057", width=3)
                    self.canvas.create_line(x+cell-inset, y+inset, x+inset, y+cell-inset,
                                            fill="#344057", width=3)
                    dot = cell * 3 / 92
                    self.canvas.create_oval(x+cell/2-dot, y+cell/2-dot,
                                            x+cell/2+dot, y+cell/2+dot,
                                            fill="#58647b", outline="")
                else:
                    self.canvas.create_rectangle(x, y, x+cell, y+cell,
                        fill="#111b2a", outline="#1e3044", width=1)
                    tile_id = self.tiles[r][c]
                    if shift:
                        if shift["axis"] == "row" and r == shift["fixed"] and shift["lo"] <= c <= shift["hi"]:
                            tile_id = shift["old_tiles"][r][c]
                        elif shift["axis"] == "col" and c == shift["fixed"] and shift["lo"] <= r <= shift["hi"]:
                            tile_id = shift["old_tiles"][r][c]
                    self.draw_tile(r, c, tile_id, shift)

        # Keep blockers visually fixed above any room tiles sliding past them.
        for r in range(self.size):
            for c in range(self.size):
                if self.floor[r][c] == "#":
                    x, y = self.cell_xy(r, c)
                    self.canvas.create_rectangle(x, y, x+cell, y+cell,
                        fill="#101725", outline="#27334a", width=2)
                    inset = cell * 24 / 92
                    self.canvas.create_line(x+inset, y+inset, x+cell-inset, y+cell-inset,
                                            fill="#344057", width=3)
                    self.canvas.create_line(x+cell-inset, y+inset, x+inset, y+cell-inset,
                                            fill="#344057", width=3)
                    dot = cell * 3 / 92
                    self.canvas.create_oval(x+cell/2-dot, y+cell/2-dot,
                                            x+cell/2+dot, y+cell/2+dot,
                                            fill="#58647b", outline="")

        # Signal relays are anchored to the board and must be visited in order.
        for relay_index, (rr, rc) in enumerate(self.relays):
            if relay_index < self.relay_progress:
                continue
            x, y = self.cell_xy(rr, rc)
            cx, cy = x+cell/2, y+cell/2
            radius = cell*0.23
            color = GOLD if relay_index == self.relay_progress else "#ba8a45"
            self.canvas.create_oval(cx-radius-3, cy-radius-3,
                                    cx+radius+3, cy+radius+3,
                                    outline="#5d482e", width=2)
            self.canvas.create_polygon(cx, cy-radius, cx+radius, cy,
                cx, cy+radius, cx-radius, cy, fill="#382e23",
                outline=color, width=2)
            self.canvas.create_text(cx, cy, text=str(relay_index+1),
                fill=color, font=("Consolas", max(7, int(cell*0.14)), "bold"))

        # The start beacon stays where this run began.
        sr, sc = LEVELS[self.level_index]["start"]
        sx, sy = self.cell_xy(sr, sc)
        self.canvas.create_text(sx+cell*10/92, sy+cell-cell*10/92, text="IN",
            anchor="sw", fill="#d3a9ff", font=("Consolas", 8, "bold"))

        er, ec = self.exit
        if shift:
            axis, fixed, lo, hi, direction, progress = (shift[k] for k in
                ("axis", "fixed", "lo", "hi", "direction", "progress"))
            er, ec = shift["old_exit"]
            moving = (er == fixed) if axis == "row" else (ec == fixed)
            along = ec if axis == "row" else er
            if moving and lo <= along <= hi:
                along_pos = along + direction * progress
                length = hi - lo + 1
                if along_pos < lo:
                    along_pos += length
                elif along_pos > hi:
                    along_pos -= length
                if axis == "row": er, ec = er, along_pos
                else: er, ec = along_pos, ec
        ex, ey = self.cell_xy(er, ec)
        pulse = 2 + 2 * (0.5 + 0.5 * math.sin(self.pulse)) * cell / 92
        margin = cell * 20 / 92
        self.canvas.create_oval(ex+margin-pulse, ey+margin-pulse, ex+cell-margin+pulse,
                                ey+cell-margin+pulse, outline="#7548ad", width=3,
                                tags=("exit_pulse",))
        margin = cell * 27 / 92
        self.canvas.create_oval(ex+margin, ey+margin, ex+cell-margin, ey+cell-margin,
                                fill="#281e48", outline=PURPLE, width=3)
        margin = cell * 37 / 92
        self.canvas.create_oval(ex+margin, ey+margin, ex+cell-margin, ey+cell-margin,
                                fill=PINK, outline="#ffe3f5", width=2)
        self.canvas.create_text(ex+cell/2, ey+cell*12/92, text="EXIT", fill="#f3d9ff",
                                font=("Consolas", 7, "bold"))

        pr, pc = self.player
        if self.player_motion:
            m = self.player_motion
            t = m["progress"]
            t = t*t*(3-2*t)
            pr = m["from"][0] + (m["to"][0]-m["from"][0]) * t
            pc = m["from"][1] + (m["to"][1]-m["from"][1]) * t
        px = PAD + pc*(cell+GAP) + cell/2
        py = PAD + pr*(cell+GAP) + cell/2
        glow = (4 + 2 * (0.5 + 0.5 * math.sin(self.pulse + 1.2))) * cell / 92
        avatar = cell * 20 / 92
        self.canvas.create_oval(px-avatar-glow, py-avatar-glow, px+avatar+glow, py+avatar+glow,
                                fill="#18493f", outline="#327d6b", width=2)
        avatar = cell * 17 / 92
        self.canvas.create_oval(px-avatar, py-avatar, px+avatar, py+avatar,
                                fill=TEAL, outline="#d6fff4", width=2)
        avatar = cell * 5 / 92
        self.canvas.create_oval(px-avatar, py-avatar, px+avatar, py+avatar,
                                fill="#effffb", outline="")

        if self.star_award:
            frame = self.star_award["frame"]
            earned = self.star_award["count"]
            left, top = BOARD_SIZE*0.14, BOARD_SIZE*0.36
            right, bottom = BOARD_SIZE*0.86, BOARD_SIZE*0.65
            self.canvas.create_rectangle(left+5, top+6, right+5, bottom+6,
                                         fill="#070b13", outline="")
            self.canvas.create_rectangle(left, top, right, bottom,
                                         fill="#111a29", outline=GOLD, width=2)
            self.canvas.create_text(BOARD_SIZE/2, top+27,
                                    text=self.star_award["message"],
                                    fill=GOLD, font=("Consolas", 17, "bold"))
            diff = self.moves - LEVELS[self.level_index]["par"]
            score_text = "PAR MET" if diff <= 0 else f"+{diff} MOVES"
            self.canvas.create_text(BOARD_SIZE/2, top+51,
                                    text=f"STAGE CLEARED  ·  {score_text}",
                                    fill=TEXT, font=("Consolas", 9, "bold"))
            for i, cx in enumerate((BOARD_SIZE/2-74, BOARD_SIZE/2, BOARD_SIZE/2+74)):
                elapsed = frame - i*4
                if i < earned:
                    t = max(0.08, min(1.0, elapsed/6))
                    bounce = 1 + 0.24 * math.sin(t*math.pi) * (1-t)
                    radius = 23 * t * bounce
                    fill, outline = GOLD, "#fff1aa"
                else:
                    radius = 16
                    fill, outline = "#273449", "#58677e"
                self.canvas.create_polygon(self.star_points(cx, top+101, radius),
                    fill=fill, outline=outline, width=2)
                if i < earned and 0 <= elapsed <= 6:
                    halo = radius + 7 + elapsed
                    self.canvas.create_oval(cx-halo, top+101-halo, cx+halo,
                        top+101+halo, outline="#d99b41", width=1)

        spec = LEVELS[self.level_index]
        tier = f"  ·  {spec['tier']}" if "tier" in spec else ""
        self.stage_label.config(text=f"STAGE {self.level_index+1:02}  /  {len(LEVELS):02}{tier}")
        self.level_title.config(text=spec["name"])
        self.moves_label.config(text=f"{self.moves:02} / {spec['par']:02}")
        if self.relays:
            self.rules_label.config(text=(
                "Collect numbered beacons in order, then catch the exit.\n\n"
                "Stars: PAR = 3; PAR+1–2 = 2; more = 1."))
            hint = f"BEACONS {self.relay_progress}/{len(self.relays)} · {spec['hint']}"
        else:
            self.rules_label.config(text=(
                "Move into an open room. The corridor slides back.\n"
                "Walls stay fixed; catch the glowing exit.\n\n"
                "Stars: PAR = 3; PAR+1–2 = 2; more = 1."))
            hint = spec["hint"]
        self.hint_label.config(text=hint)
        self.status_label.config(text=self.message, fg=self.message_color)
        self.draw_level_select()

    def draw_level_select(self):
        c = self.level_canvas
        c.delete("all")
        for slot in range(8):
            i = self.level_page * 8 + slot
            col, row = slot % 4, slot // 4
            x, y = 2 + col*75, 2 + row*49
            unlocked = i < len(LEVELS) and i <= self.unlocked
            selected = i == self.level_index
            completed = i in self.completed
            fill = "#1d3b3a" if selected else (PANEL_2 if unlocked else "#111723")
            outline = TEAL if selected else ("#34506b" if unlocked else "#202a39")
            c.create_rectangle(x, y, x+68, y+40, fill=fill, outline=outline, width=2)
            label = (("★" * self.level_stars.get(i, 1)) if completed
                     else (f"{i+1:02}" if unlocked else "· ·")) if i < len(LEVELS) else ""
            c.create_text(x+34, y+20, text=label,
                fill=GOLD if completed else (TEAL if selected else (TEXT if unlocked else "#59667a")),
                font=("Consolas", 12, "bold"))
        pages = (len(LEVELS) + 7) // 8
        c.create_rectangle(4, 103, 104, 130, fill=PANEL_2,
                           outline="#34506b", width=1)
        c.create_text(54, 116, text="‹  PREV", fill=TEXT if self.level_page else "#59667a",
                      font=("Consolas", 8, "bold"))
        c.create_text(153, 116, text=f"PAGE {self.level_page+1} / {pages}",
                      fill=MUTED, font=("Consolas", 8, "bold"))
        c.create_rectangle(202, 103, 302, 130, fill=PANEL_2,
                           outline="#34506b", width=1)
        c.create_text(252, 116, text="NEXT  ›", fill=TEXT if self.level_page+1 < pages else "#59667a",
                      font=("Consolas", 8, "bold"))

    def pick_level(self, event):
        pages = (len(LEVELS) + 7) // 8
        if event.y >= 100:
            if event.x < 150 and self.level_page > 0:
                self.level_page -= 1
            elif event.x >= 200 and self.level_page + 1 < pages:
                self.level_page += 1
            self.draw_level_select()
            return
        col = max(0, min(3, (event.x-2)//75))
        row = max(0, min(1, (event.y-2)//49))
        index = self.level_page * 8 + int(row*4+col)
        if index <= self.unlocked and index < len(LEVELS) and not self.busy:
            self.load_level(index)
            self.message = "STAGE LOADED. FIND THE EXIT."
            self.message_color = TEAL
            self.next_button.config(state="disabled", text="NEXT LEVEL  [ENTER]")
            self.draw_board()

    def find_segment(self, r, c, dr, dc):
        if dc:
            lo = hi = c
            while lo > 0 and self.floor[r][lo-1] != "#": lo -= 1
            while hi < self.size-1 and self.floor[r][hi+1] != "#": hi += 1
            return "row", r, lo, hi
        lo = hi = r
        while lo > 0 and self.floor[lo-1][c] != "#": lo -= 1
        while hi < self.size-1 and self.floor[hi+1][c] != "#": hi += 1
        return "col", c, lo, hi

    def move(self, dr, dc):
        if self.busy or self.won:
            return
        r, c = self.player
        nr, nc = r+dr, c+dc
        if not (0 <= nr < self.size and 0 <= nc < self.size) or self.floor[nr][nc] == "#":
            self.message = "WALL BLOCKED THAT MOVE. TRY ANOTHER LANE."
            self.message_color = PINK
            self.draw_board()
            self.root.after(550, self.clear_status)
            return
        self.busy = True
        self.moves += 1
        self.player_motion = {"from": (r, c), "to": (nr, nc), "progress": 0.0}
        self.begin_shift((nr, nc), dr, dc)

    def begin_shift(self, destination, dr, dc):
        r, c = destination
        # Move the avatar and the entered corridor together in one animation.
        direction = -dc if dc else -dr
        axis, fixed, lo, hi = self.find_segment(r, c, dr, dc)
        old_tiles = [row[:] for row in self.tiles]
        line = self.tiles[r][lo:hi+1] if axis == "row" else [self.tiles[i][c] for i in range(lo, hi+1)]
        old_exit = self.exit
        new_line = line[-direction:] + line[:-direction]
        # direction is +1 for right/down and -1 for left/up; list rotation follows it.
        if axis == "row":
            self.tiles[r][lo:hi+1] = new_line
        else:
            for i, value in enumerate(new_line): self.tiles[lo+i][c] = value
        er, ec = self.exit
        if axis == "row" and er == r and lo <= ec <= hi:
            ec = lo + ((ec-lo+direction) % (hi-lo+1))
        elif axis == "col" and ec == c and lo <= er <= hi:
            er = lo + ((er-lo+direction) % (hi-lo+1))
        self.exit = (er, ec)
        self.animation = {"kind": "shift", "axis": axis, "fixed": fixed,
                          "lo": lo, "hi": hi, "direction": direction,
                          "progress": 0.0, "old_exit": old_exit,
                          "old_tiles": old_tiles}
        self.draw_board()
        self.animate_turn(0)

    def animate_turn(self, frame):
        steps = 9
        if frame <= steps:
            t = frame / steps
            progress = t*t*(3-2*t)
            self.animation["progress"] = progress
            self.player_motion["progress"] = progress
            self.draw_board()
            self.root.after(14, lambda: self.animate_turn(frame+1))
            return
        self.player = self.player_motion["to"]
        self.player_motion = None
        self.animation = None
        self.busy = False
        collected_relay = False
        if (self.relay_progress < len(self.relays) and
                self.player == self.relays[self.relay_progress]):
            self.relay_progress += 1
            collected_relay = True
        if self.player == self.exit and self.relay_progress == len(self.relays):
            self.won = True
            self.completed.add(self.level_index)
            self.unlocked = min(len(LEVELS)-1, max(self.unlocked, self.level_index+1))
            earned = self.stars_for(self.level_index, self.moves)
            self.level_stars[self.level_index] = max(
                self.level_stars.get(self.level_index, 0), earned)
            award_message = {3: "EXCELLENT", 2: "GOOD", 1: "TRY BETTER"}[earned]
            self.star_award = {"count": earned, "frame": 0,
                               "message": award_message}
            self.message = f"{award_message}! EXIT CAUGHT."
            self.message_color = TEAL
            if self.level_index + 1 < len(LEVELS):
                self.next_button.config(state="normal", text="NEXT LEVEL  [ENTER]")
            else:
                self.next_button.config(state="disabled", text="ALL STAGES CLEARED")
        elif self.relays and self.player == self.exit and self.relay_progress < len(self.relays):
            remaining = len(self.relays) - self.relay_progress
            self.message = f"EXIT LOCKED. {remaining} SIGNAL BEACON(S) REMAIN."
            self.message_color = PINK
        elif collected_relay:
            self.message = f"SIGNAL BEACON {self.relay_progress}/{len(self.relays)} SECURED."
            self.message_color = GOLD
        else:
            self.message = "CORRIDOR SHIFTED. WHERE WILL THE EXIT GO NEXT?"
            self.message_color = BLUE
        self.draw_board()
        if self.star_award:
            self.play_star_sound(self.star_award["count"])
            self.animate_star_award(0)

    @staticmethod
    def stars_for(level_index, moves):
        par = LEVELS[level_index]["par"]
        if moves <= par:
            return 3
        if moves <= par + 2:
            return 2
        return 1

    def play_star_sound(self, star_count):
        if winsound is None:
            try:
                self.root.bell()
            except tk.TclError:
                pass
            return
        sound_data = make_star_chime(star_count)

        def play():
            try:
                winsound.PlaySound(sound_data, winsound.SND_MEMORY)
            except RuntimeError:
                try:
                    winsound.MessageBeep()
                except RuntimeError:
                    pass

        threading.Thread(target=play, daemon=True).start()

    @staticmethod
    def star_points(cx, cy, radius):
        points = []
        inner = radius * 0.44
        for i in range(10):
            angle = -math.pi/2 + i*math.pi/5
            r = radius if i % 2 == 0 else inner
            points.extend((cx + math.cos(angle)*r, cy + math.sin(angle)*r))
        return points

    def animate_star_award(self, frame):
        if not self.star_award:
            return
        self.star_award["frame"] = frame
        self.draw_board()
        if frame < 18:
            self.root.after(55, lambda: self.animate_star_award(frame+1))
        else:
            self.star_award = None
            self.draw_board()

    def clear_status(self):
        if not self.busy and not self.won:
            self.message = LEVELS[self.level_index]["hint"].upper()
            self.message_color = TEAL
            self.draw_board()

    def reset_level(self):
        self.load_level(self.level_index)
        self.message = "STAGE RESET. TRY A NEW ROUTE."
        self.message_color = TEAL
        self.next_button.config(state="disabled", text="NEXT LEVEL  [ENTER]")
        self.draw_board()

    def next_level(self):
        if self.level_index in self.completed and self.level_index+1 < len(LEVELS):
            self.load_level(self.level_index+1)
            self.level_page = self.level_index // 8
            self.message = "NEW STAGE LOADED. YOU'VE GOT THIS."
            self.message_color = TEAL
            self.next_button.config(state="disabled", text="NEXT LEVEL  [ENTER]")
            self.draw_board()

    def animate_idle(self):
        self.pulse += 0.19
        rings = self.canvas.find_withtag("exit_pulse")
        if rings:
            coords = self.canvas.coords(rings[0])
            if len(coords) == 4:
                cx = (coords[0] + coords[2]) / 2
                cy = (coords[1] + coords[3]) / 2
                radius = (self.cell_size * (0.5 - 20/92) +
                          (2 + 2 * (0.5 + 0.5 * math.sin(self.pulse))) * self.cell_size / 92)
                self.canvas.coords(rings[0], cx-radius, cy-radius,
                                   cx+radius, cy+radius)
        self.root.after(90, self.animate_idle)

if __name__ == "__main__":
    root = tk.Tk()
    game = ShiftRoom(root)
    root.mainloop()