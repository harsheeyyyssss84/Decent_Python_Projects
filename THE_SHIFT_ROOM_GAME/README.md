### SHIFT//ROOM

**A neon puzzle game about moving rooms, shifting corridors, and catching an exit that never stays still.**

SHIFT//ROOM is a small, self-contained puzzle game made with Python and Tkinter. Move through a grid of rooms, watch the corridor slide with you, and plan a route so the glowing exit shifts onto your position. The 6×6 and 7×7 campaigns add numbered signal beacons that must be collected in order before the exit unlocks.

## Features

- **72 custom levels**, with distinct wall layouts and move targets
- **Three board sizes:** levels 1–24 use a 5×5 grid, levels 25–48 use a 6×6 grid, and levels 49–72 use a 7×7 grid
- **A rising difficulty curve:** later campaigns move from Medium through Hard, Harder, and the toughest tiers
- **Simultaneous player and room movement**, plus a pulsing exit
- **Ordered signal beacons** in levels 25–72, creating multi-step routes across the larger boards
- **A paired portal room** in the final stage: step onto either neon pad to warp to its partner, with beacon order still enforced
- **A richer neon console look**, with brighter room edges, inset circuitry, glowing portal pads, and a clearer level map
- **Three-star ratings** based on how your move count compares with the level's PAR
- **Animated star awards**, with a matching jingle and an `EXCELLENT`, `GOOD`, or `TRY BETTER` message
- **Level selector** with pages for the full campaign; new levels unlock as you progress
- **No third-party Python packages**

## How to Play

1. Move one room with an arrow key or WASD.
2. The connected corridor segment you entered slides one room in the opposite direction.
3. Walls stay fixed and split corridors into separate segments.
4. In levels 1–24, catch the exit by landing on its position after the corridor shifts.
5. In levels 25–72, collect the numbered beacons in order first; then catch the exit.

The **IN** marker shows where the level starts. The teal marker is your player. Crossed rooms are fixed walls. Colored room tiles and the exit move when their corridor shifts. Numbered gold markers are fixed beacons; collect them in order to unlock the exit in the larger campaigns. In the final stage, the two neon portal pads stay fixed while rooms slide underneath them. Landing on either pad instantly warps you to the other one.

**First level tip:** move right twice.

## Star Ratings

Your score is based on the number of moves used to finish the level:

| Result | Rating |
| --- | --- |
| At or below PAR | ★★★ |
| 1–2 moves above PAR | ★★ |
| 3 or more moves above PAR | ★ |

The level selector always shows each stage number, including locked stages. Completed stages also show their best star count in a small badge. Replaying a level can improve its rating. Progress and ratings are kept for the current game session and reset when the game closes.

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
| 25–30 | 6×6 | Hard |
| 31–36 | 6×6 | Harder |
| 37–42 | 6×6 | Very hard |
| 43–48 | 6×6 | Hardest |
| 49–54 | 7×7 | Very hard |
| 55–60 | 7×7 | Extreme |
| 61–66 | 7×7 | Nightmare |
| 67–72 | 7×7 | Impossible |

Each level has a PAR move target. The 6×6 campaign has exact PAR values from 14 to 38 moves and uses one to four ordered beacons to prevent simple loop routes. Levels 49–71 have PAR values from 59 to 143 moves and require nine to fifteen ordered beacons. The final level raises PAR to 181 and adds the paired portal pads, so the seventh beacon sends you across the board while you still have to complete the full signal sequence.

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
- `relays`: optional ordered beacon coordinates for levels that require them
- `par`: the move target used for star scoring
- `hint`: the short clue shown in the game

Levels 25–48 also include `tier`, the difficulty label shown in the game.

Make sure the start and exit are placed on open rooms and that each map row has the same number of characters.

## Built With

- Python 3
- Tkinter and the Python standard library