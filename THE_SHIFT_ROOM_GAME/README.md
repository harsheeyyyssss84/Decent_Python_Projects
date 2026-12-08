SHIFT//ROOM

**A neon puzzle game about moving rooms, shifting corridors, and catching an exit that never stays still.**

SHIFT//ROOM is a small, self-contained puzzle game made with Python and Tkinter. Move through a grid of rooms, watch the corridor slide after each step, and plan your route so the glowing exit shifts onto your position.

## Features

- **48 custom levels**, with distinct wall layouts and move targets, BTW MORE ARE TO COME, DW ;)
- **Two board sizes:** levels 1–24 use a 5×5 grid; levels 25–48 use a 6×6 grid
- **A rising difficulty curve:** the 6×6 campaign moves through Medium, Hard, Harder, and Hardest tiers
- **Animated room shifts**, a moving player marker, and a pulsing exit
- **Three-star ratings** based on how your move count compares with the level's PAR
- **Star-award animation** when you finish a level
- **Level selector** with pages for the full campaign; new levels unlock as you progress
- **No third-party Python packages**

## How to Play

1. Move one room with an arrow key or WASD.
2. The connected corridor segment you entered slides one room in the opposite direction.
3. Walls stay fixed and split corridors into separate segments.
4. Catch the exit by landing on its position after the corridor shifts.

The **IN** marker shows where the level starts. The teal marker is your player. Crossed rooms are fixed walls. Colored room tiles and the exit move when their corridor shifts.

**First level tip:** move right twice.

## Star Ratings

Your score is based on the number of moves used to finish the level:

| Result | Rating |
| --- | --- |
| At or below PAR | ★★★ |
| 1–2 moves above PAR | ★★ |
| 3 or more moves above PAR | ★ |

The level selector shows the best rating you have earned for each completed level. Replaying a level can improve its rating. Progress and ratings are kept for the current game session and reset when the game closes.

## Controls

| Input | Action |
| --- | --- |
| Arrow keys or **W A S D** | Move |
| **R** | Restart the current level |
| **Enter** | Continue to the next level after winning |
| Click a level tile | Replay an unlocked level |
| **‹ PREV / NEXT ›** | Browse level-selector pages |

## Getting Started

### Requirements

- Python 3
- Tkinter, included with most standard Python installations

On some Linux distributions, Tkinter is packaged separately. Install your distribution's `python3-tk` package if `tkinter` is missing.

### Run the Game

Clone or download this repository, open a terminal in the project folder, then run:

```bash
python main.py
```

On systems where Python 3 uses the `python3` command:

```bash
python3 main.py
```

On Windows, you can also use the Python launcher:

```powershell
py main.py
```

No virtual environment or `pip install` step is needed.

## Campaign

| Levels | Board | Difficulty |
| --- | --- | --- |
| 1–24 | 5×5 | Introductory through expert |
| 25–30 | 6×6 | Medium |
| 31–36 | 6×6 | Hard |
| 37–42 | 6×6 | Harder |
| 43–48 | 6×6 | Hardest |

Each level has a PAR move target. The later 6×6 puzzles introduce longer routes, tightly connected corridors, dead ends, and more involved exit-shifting sequences.

## Project Files

```text
SHIFT-ROOM/
├── main.py      # Game, level data, drawing, animation, and controls
└── README.md    # Project information and instructions
```

## Creating More Levels

Level data is stored near the top of `main.py` in the `LEVELS` list. Each entry contains:

- `name`: the level title
- `map`: a square list of strings; `.` is an open room and `#` is a wall
- `start`: the starting row and column, counting from zero
- `exit`: the exit row and column, counting from zero
- `par`: the move target used for star scoring
- `hint`: the short clue shown in the game

Levels 25–48 also include `tier`, the difficulty label shown in the game.

Make sure the start and exit are placed on open rooms and that each map row has the same number of characters.

## Built With

- Python 3
- Tkinter and the Python standard library
