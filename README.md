# Gesture Rock Paper Scissors AI

An interactive game where you play **Rock Paper Scissors** against an AI opponent using hand gestures detected through your webcam.

## Features

- **Hand gesture detection** — Rock, Paper, Scissors via webcam
- **Animated countdown** — Pulsing 3, 2, 1, SHOW MOVE
- **Gesture prediction** — Live AI prediction of your hand gesture
- **Sound effects** — Beeps for countdown, win/lose/draw, match victory
- **Best of 5** — First to win 3 rounds wins the match
- **AI gesture display** — Visual icons showing both your move and the AI’s move

## How It Works

1. The program opens your webcam
2. Press **SPACE** to start a round
3. Countdown: **3 → 2 → 1 → SHOW MOVE** (animated)
4. Show your hand gesture:
   - **Rock** — Closed fist (0 fingers up)
   - **Scissors** — Index + middle fingers extended
   - **Paper** — Open palm (5 fingers up)
5. The AI randomly selects its move — both moves appear with hand icons
6. Winner is determined, score updates, sounds play
7. First to 3 wins the match; press SPACE to play again

## Tech Stack

- **opencv-python** — Webcam capture and display
- **mediapipe** — Hand landmark detection
- **numpy** — Numerical operations
- **pygame** — Sound effects

## Installation

```bash
pip install -r requirements.txt
```

**New to the project?** See **[SETUP.md](SETUP.md)** for full setup (Windows, VS Code, troubleshooting).

## Run the Game

```bash
python main.py
```

- **SPACE** — Start round / Play again after match
- **Q** or **Escape** — Quit

## Presentation Docs

Detailed, presentation-style documentation is in [`docs/`](docs/):

| Document | Content |
|----------|---------|
| [00_INDEX](docs/00_INDEX.md) | Navigation & suggested flow |
| [SETUP](SETUP.md) | **Install & run on Windows** (GitHub clone) |
| [01_PROJECT_OVERVIEW](docs/01_PROJECT_OVERVIEW.md) | What, why, features |
| [02_SYSTEM_ARCHITECTURE](docs/02_SYSTEM_ARCHITECTURE.md) | Components & flow |
| [03_GESTURE_DETECTION](docs/03_GESTURE_DETECTION.md) | How gesture recognition works |
| [04_USER_GUIDE](docs/04_USER_GUIDE.md) | How to play, tips |
| [05_TECHNICAL_BUILD](docs/05_TECHNICAL_BUILD.md) | Libraries, OpenCV/MediaPipe methods, code explanation |

## Project Structure

```
gesture-rps-ai/
├── main.py              # Entry point, game loop, state management
├── hand_tracker.py      # MediaPipe hand detection & finger positions
├── gesture_detector.py  # Rock/Paper/Scissors from finger state
├── game_logic.py        # Winner logic & AI move selection
├── ui_renderer.py       # UI overlay, animated countdown, icons
├── assets.py            # Gesture icon generation
├── sounds.py            # Sound effects (pygame)
├── utils.py             # Constants & utilities
├── requirements.txt
├── README.md
└── docs/
    ├── 00_INDEX.md
    ├── 01_PROJECT_OVERVIEW.md
    ├── 02_SYSTEM_ARCHITECTURE.md
    ├── 03_GESTURE_DETECTION.md
    ├── 04_USER_GUIDE.md
    └── 05_TECHNICAL_BUILD.md
```

## Gesture Logic

| Gesture   | Fingers Up        |
|-----------|-------------------|
| Rock      | 0 (closed fist)   |
| Scissors  | 2 (index + middle)|
| Paper     | 5 (open palm)     |

## Game Rules

- Rock beats Scissors  
- Scissors beats Paper  
- Paper beats Rock  
