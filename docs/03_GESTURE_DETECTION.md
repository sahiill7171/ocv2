# ✋ Gesture Detection

## How the AI Recognizes Your Hand

---

## Two-Stage Pipeline

```
   Frame from Webcam
          │
          ▼
   ┌──────────────────────┐
   │  MediaPipe           │
   │  GestureRecognizer   │  ──►  Closed_Fist? Victory? Open_Palm?
   │  (Pre-trained)       │       → Rock / Scissors / Paper
   └──────────┬───────────┘
              │
              │ If confident (score ≥ 0.5)
              ▼
         Use result ✓
              │
              │ Else: Fallback
              ▼
   ┌──────────────────────┐
   │  MediaPipe           │
   │  HandLandmarker      │  ──►  21 hand landmarks (x, y, z)
   └──────────┬───────────┘
              │
              ▼
   ┌──────────────────────┐
   │  Rule-Based Logic    │  ──►  Count fingers "up"
   │  (Our custom code)   │       → Rock / Scissors / Paper
   └─────────────────────┘
```

---

## Gesture Recognizer Mapping

MediaPipe’s pre-trained model outputs:

| Model Output   | Our Gesture | Confidence      |
|----------------|-------------|------------------|
| `Closed_Fist`  | **Rock**    | ≥ 0.5 (default)  |
| `Victory`      | **Scissors**| ≥ 0.4 (relaxed)  |
| `Open_Palm`    | **Paper**   | ≥ 0.5            |

---

## Landmark-Based Fallback

When GestureRecognizer is unsure, we use **finger positions**:

### Finger "Up" Logic

A finger is **extended** if *either*:

1. **Y-position:** Tip is above PIP joint (smaller y in image)
2. **Distance:** Tip is farther from wrist than PIP

### Gesture Rules

| Gesture   | Condition                              |
|-----------|----------------------------------------|
| **Rock**  | 0–1 fingers extended (index, middle, ring, pinky) |
| **Scissors** | Index + middle up; ring + pinky down   |
| **Paper** | 4 fingers up (or 3: index + middle + ring) |

---

## Scissors Optimization

Scissors is harder, so we adjust:

```
┌─────────────────────────────────────────────────────────┐
│  Index & Middle  →  LENIENT thresholds (more likely up) │
│  Ring & Pinky    →  STRICT thresholds (less false up)   │
│  Victory (GR)    →  Lower confidence bar (0.4)          │
└─────────────────────────────────────────────────────────┘
```

---

## Stability: Majority Voting

Raw detections can flicker. We use **voting**:

```
Frame 1: Rock    ┐
Frame 2: Rock    │
Frame 3: Paper   ├──► Most common in window = Rock ✓
Frame 4: Rock    │
Frame 5: Rock    ┘
```

- Need **2+** same gesture
- Prefer **recent** frames
- Reduces single-frame misclassifications

---

## Key Landmark Indices

```
        8 (Index Tip)    12 (Middle Tip)
              \             /
               \           /
                \         /
                 \       /
                  \     /
                   \   /
                    \ /
               Wrist (0)
```

---

**Next:** [04 — User Guide →](04_USER_GUIDE.md)
