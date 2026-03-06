# 🏗️ System Architecture

## High-Level Flow

---

## The Big Picture

```
                    ┌─────────────┐
                    │   WEBCAM    │
                    └──────┬──────┘
                           │ Video Frames
                           ▼
┌──────────────────────────────────────────────────────────────┐
│                     MAIN GAME LOOP                            │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────────────┐   │
│  │ Hand Tracker │→ │   Gesture   │→ │   Game Logic &      │   │
│  │  (MediaPipe) │  │   Detector  │  │   UI Renderer      │   │
│  └─────────────┘  └─────────────┘  └─────────────────────┘   │
└──────────────────────────────────────────────────────────────┘
                           │
                           ▼
                    ┌─────────────┐
                    │   DISPLAY   │
                    │  + SOUNDS   │
                    └─────────────┘
```

---

## Component Responsibilities

### 1️⃣ **main.py** — Orchestrator

| Responsibility        | Description                              |
|------------------------|------------------------------------------|
| Webcam initialization  | Open CV capture, set resolution         |
| Game state machine     | WAITING → COUNTDOWN → CAPTURING → RESULT |
| Input handling         | SPACE to start, Q to quit                |
| Coordination           | Tie all modules together                 |

---

### 2️⃣ **hand_tracker.py** — Vision Engine

| Responsibility        | Description                              |
|------------------------|------------------------------------------|
| Hand detection         | MediaPipe HandLandmarker + GestureRecognizer |
| Finger positions       | 21 landmarks per hand                    |
| Gesture output         | Rock / Paper / Scissors or None           |
| Hybrid detection       | Pre-trained model + landmark fallback     |

---

### 3️⃣ **gesture_detector.py** — Vote & Decide

| Responsibility        | Description                              |
|------------------------|------------------------------------------|
| Stable gesture         | Majority vote over recent frames         |
| Reduce jitter          | Require 2+ consistent detections         |
| Recent bias            | Later frames weighted more               |

---

### 4️⃣ **game_logic.py** — Rules Engine

| Responsibility        | Description                              |
|------------------------|------------------------------------------|
| Winner determination   | Rock > Scissors > Paper > Rock           |
| AI move                | Random choice each round                 |
| Score updates          | Track player vs AI wins                  |

---

### 5️⃣ **ui_renderer.py** — Visual Layer

| Responsibility        | Description                              |
|------------------------|------------------------------------------|
| Title & scoreboard     | Dark theme, gold accents                 |
| Countdown animation    | Pulsing numbers, glow effect             |
| YOU vs AI panel        | Side-by-side gesture icons               |
| Winner banner          | Match result display                     |

---

### 6️⃣ **Supporting Modules**

| Module     | Role                                      |
|-----------|-------------------------------------------|
| **assets.py** | Generate Rock/Paper/Scissors hand icons  |
| **sounds.py** | Beeps, win/lose tones (Pygame)          |
| **utils.py**  | Constants, model download paths         |

---

## State Machine

```
     ┌──────────┐
     │ WAITING  │ ◄──────────────────────┐
     │ Press SPACE                        │
     └────┬─────┘                         │
          │                               │
          ▼                               │
     ┌──────────┐                         │
     │COUNTDOWN │  3, 2, 1, SHOW MOVE     │
     └────┬─────┘                         │
          │                               │
          ▼                               │
     ┌──────────┐                         │
     │CAPTURING │  2 sec gesture window   │
     └────┬─────┘                         │
          │                               │
          ▼                               │
     ┌──────────┐                         │
     │ RESULT   │  Winner + cooldown      │
     └────┬─────┘                         │
          │                               │
          └───────────────────────────────┘
```

---

**Next:** [03 — Gesture Detection →](03_GESTURE_DETECTION.md)
