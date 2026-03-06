# 📖 User Guide

## How to Play

---

## Quick Start

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run the game
python main.py
```

---

## Controls

| Key        | Action                          |
|-----------|----------------------------------|
| **SPACE** | Start round / Play again         |
| **Q**     | Quit game                        |
| **ESC**   | Quit game                        |

---

## Game Flow

### Step 1: Waiting
- Screen shows: **"Press SPACE to start round"**
- Press SPACE to begin a round

---

### Step 2: Countdown
- **3** … **2** … **1** … **SHOW MOVE**
- About 1 second per number
- Prepare your hand during this phase

---

### Step 3: Show Your Move
- You have about **2 seconds**
- Hold your gesture in front of the camera
- Both your move and the AI’s move are shown

---

### Step 4: Result
- Winner is displayed
- Score updates (e.g. YOU 2 : 1 AI)
- After 2 seconds, you can start the next round with SPACE

---

## Gesture Guide

### ✊ Rock
- **Closed fist**
- All fingers curled
- Thumb can be in or out

### ✌️ Scissors
- **Index + middle** extended in a V
- Ring and pinky **curled**
- Keep index and middle clearly separated

### ✋ Paper
- **Open palm**
- All fingers extended and spread
- Palm facing the camera

---

## Tips for Best Detection

| Tip                     | Why it helps                          |
|-------------------------|----------------------------------------|
| Good lighting           | Clearer hand boundaries                |
| Plain background        | Less distraction for the model         |
| Hand fully in frame     | All landmarks visible                  |
| Hold pose briefly       | Voting can pick a stable result        |
| Camera at eye level     | Natural hand angle                     |

---

## Match Rules

- **Best of 5:** First to 3 wins
- At match end: **"Player/AI WINS THE MATCH!"**
- Press SPACE to start a new match

---

## Troubleshooting

| Issue              | Suggestion                              |
|--------------------|------------------------------------------|
| No hand detected   | Move hand toward camera, improve light   |
| Wrong gesture      | Hold pose longer, simplify gesture       |
| Scissors misread   | Spread index & middle, keep others down |
| Webcam not opening | Check permissions, try different camera  |

---

**Back to:** [01 — Project Overview ←](01_PROJECT_OVERVIEW.md)
