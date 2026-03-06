# 🔧 Technical Build Documentation

## How This Project Was Built — Libraries, Methods & Code Explanation

---

## Dependencies

```text
requirements.txt
├── opencv-python  ≥ 4.8.0    # Computer vision, webcam, image processing
├── mediapipe      ≥ 0.10.0   # Hand landmarks & gesture recognition
├── numpy          ≥ 1.24.0   # Numerical arrays, math
└── pygame         ≥ 2.5.0    # Sound effects
```

---

## 1. OpenCV (`cv2`)

### Purpose

- Webcam capture
- Image manipulation
- UI drawing
- Window display

### Imports

```python
import cv2
```

### Methods & Constants Used

| Method / Constant | File(s) | Purpose |
|-------------------|---------|---------|
| `cv2.VideoCapture(0)` | main.py | Open default webcam (index 0) |
| `cap.read()` | main.py | Read next frame as (ret, frame) |
| `cap.set(cv2.CAP_PROP_*)` | main.py | Set width, height, FPS |
| `cap.isOpened()` | main.py | Check if webcam opened |
| `cap.release()` | main.py | Release webcam |
| `cv2.flip(frame, 1)` | main.py | Mirror frame horizontally |
| `cv2.waitKey(1)` | main.py | Non-blocking key input (1 ms) |
| `cv2.imshow(title, frame)` | main.py | Display frame in window |
| `cv2.destroyAllWindows()` | main.py | Close all OpenCV windows |
| `cv2.cvtColor(src, cv2.COLOR_BGR2RGB)` | hand_tracker.py | Convert BGR → RGB for MediaPipe |
| `cv2.resize(src, (w, h))` | ui_renderer.py, assets.py | Resize image |
| `cv2.rectangle(img, pt1, pt2, color, thickness)` | ui_renderer.py | Draw rectangles |
| `cv2.circle(img, center, radius, color, thickness)` | ui_renderer.py, assets.py | Draw circles |
| `cv2.putText(img, text, org, font, scale, color, thickness)` | ui_renderer.py, assets.py | Draw text |
| `cv2.getTextSize(text, font, scale, thickness)` | ui_renderer.py | Get text bounding box |
| `cv2.addWeighted(src1, alpha, src2, beta, gamma)` | ui_renderer.py | Alpha-blend two images |
| `cv2.line(img, pt1, pt2, color, thickness)` | ui_renderer.py | Draw lines |
| `cv2.GaussianBlur(src, (w,h), sigma)` | ui_renderer.py | Blur for soft mask |
| `cv2.threshold(src, thresh, maxval, type)` | ui_renderer.py | Binary threshold for mask |
| `cv2.COLOR_BGR2GRAY` | ui_renderer.py | Convert BGR to grayscale |
| `cv2.fillConvexPoly(img, pts, color)` | assets.py | Fill polygon |
| `cv2.polylines(img, [pts], closed, color, thickness)` | assets.py | Draw polygon outline |
| `cv2.ellipse(img, center, axes, angle, start, end, ...)` | assets.py | Draw ellipse |
| `cv2.FONT_HERSHEY_SIMPLEX` | ui_renderer.py, assets.py | Font style |
| `cv2.FONT_HERSHEY_DUPLEX` | ui_renderer.py | Bold font style |
| `cv2.LINE_AA` | ui_renderer.py, assets.py | Antialiased lines |

### OpenCV Constants

```python
cv2.CAP_PROP_FRAME_WIDTH   # 3
cv2.CAP_PROP_FRAME_HEIGHT  # 4
cv2.CAP_PROP_FPS           # 5
cv2.COLOR_BGR2RGB          # 4
cv2.COLOR_BGR2GRAY         # 6
cv2.THRESH_BINARY          # 0
```

---

## 2. MediaPipe

### Purpose

- Hand landmark detection (21 points per hand)
- Pre-trained gesture recognition (Closed_Fist, Victory, Open_Palm)
- Hybrid pipeline for Rock / Paper / Scissors

### Imports

```python
from mediapipe.tasks import python
from mediapipe.tasks.python import vision
from mediapipe.tasks.python.vision.core import image as mp_image
```

### Classes & Methods

| Class / Method | File | Purpose |
|----------------|------|---------|
| `python.BaseOptions(model_asset_path=...)` | hand_tracker.py | Load `.task` model file |
| `vision.HandLandmarkerOptions(...)` | hand_tracker.py | Configure hand landmarker |
| `vision.HandLandmarker.create_from_options(opts)` | hand_tracker.py | Create landmarker instance |
| `landmarker.detect(mp_image)` | hand_tracker.py | Detect hands, return landmarks |
| `vision.GestureRecognizerOptions(...)` | hand_tracker.py | Configure gesture recognizer |
| `vision.GestureRecognizer.create_from_options(opts)` | hand_tracker.py | Create recognizer instance |
| `recognizer.recognize(mp_image)` | hand_tracker.py | Classify gesture (Closed_Fist, Victory, etc.) |
| `mp_image.Image(format=..., data=ndarray)` | hand_tracker.py | Wrap numpy array as MediaPipe image |

### HandLandmarkerOptions

```python
HandLandmarkerOptions(
    base_options=BaseOptions(model_asset_path="hand_landmarker.task"),
    num_hands=1,
    min_hand_detection_confidence=0.5,
    min_hand_presence_confidence=0.5,
    min_tracking_confidence=0.5,
)
```

### Result Structure

```python
# HandLandmarker result
result.hand_landmarks      # List[List[NormalizedLandmark]] — 21 points, x,y,z in [0,1]
result.hand_world_landmarks  # 3D world coordinates

# GestureRecognizer result
result.gestures[0][0].category_name  # e.g. "Closed_Fist", "Victory", "Open_Palm"
result.gestures[0][0].score          # Confidence 0–1
```

### Landmark Indices Used

```python
WRIST = 0
THUMB_TIP = 4, THUMB_IP = 3
INDEX_TIP = 8, INDEX_PIP = 6, INDEX_MCP = 5
MIDDLE_TIP = 12, MIDDLE_PIP = 10, MIDDLE_MCP = 9
RING_TIP = 16, RING_PIP = 14, RING_MCP = 13
PINKY_TIP = 20, PINKY_PIP = 18, PINKY_MCP = 17
```

---

## 3. NumPy

### Purpose

- Image arrays (frames, overlays)
- Icon generation (zeros, shape)
- Sound synthesis (sine waves)
- Mask arithmetic for blending

### Imports

```python
import numpy as np
```

### Methods Used

| Method | File | Purpose |
|--------|------|---------|
| `np.zeros((h, w, 3), dtype=np.uint8)` | assets.py | Create blank BGR image |
| `np.array([...], np.int32)` | assets.py | Polygon points for fillConvexPoly |
| `np.linspace(0, t, n, endpoint=False)` | sounds.py | Time samples for sine wave |
| `np.sin(2 * np.pi * freq * t)` | sounds.py | Sine wave for beep |
| `np.exp(-k * t)` | sounds.py | Decay envelope |
| `np.concatenate(...)` | sounds.py | Concatenate sound buffers |
| `astype(np.int16)` | sounds.py | Convert to 16-bit audio |
| Array indexing `roi * (1 - mask)` | ui_renderer.py | Alpha-blend with mask |

---

## 4. Pygame

### Purpose

- Play sound effects
- Synthesize beeps and tones
- Cross-platform audio

### Imports

```python
import pygame  # Lazy import in sounds.py
pygame.mixer
pygame.sndarray
```

### Methods Used

| Method | File | Purpose |
|--------|------|---------|
| `pygame.mixer.init(frequency, size, channels, buffer)` | sounds.py | Init audio mixer |
| `pygame.sndarray.make_sound(numpy_array)` | sounds.py | Create Sound from int16 array |
| `sound.play()` | sounds.py | Play sound non-blocking |

---

## 5. Standard Library

| Module | Usage |
|--------|-------|
| `time` | `perf_counter()` for FPS, elapsed time |
| `math` | `sqrt()`, `sin()` for distance, animation |
| `random` | `choice()` for AI move |
| `os` | `path`, `dirname`, `abspath` for model paths |
| `urllib.request` | `urlretrieve()` to download models |
| `dataclasses` | `@dataclass` for FingerPositions |
| `typing` | `Optional`, type hints |
| `collections` | `Counter` for gesture voting |

---

## File-by-File Code Explanation

---

### `main.py` — Game Loop

```python
# Webcam: OpenCV VideoCapture
cap = cv2.VideoCapture(0)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
```

- Opens default camera.
- Sets 640×480 resolution and 30 FPS for stable performance.

```python
# Mirror frame so gestures feel natural (like a mirror)
frame = cv2.flip(frame, 1)
```

- Horizontal flip for mirror-like view.

```python
# State machine: WAITING → COUNTDOWN → CAPTURING → RESULT → (loop)
result = hand_tracker.process_frame(frame)
detected_gesture = result[1] if result else None
```

- Hand tracker runs every frame.
- If hand detected, `result` is `(FingerPositions, gesture)`; else `None`.

```python
# FPS limiting
frame_delay = 1.0 / TARGET_FPS  # ~33ms
if elapsed < frame_delay:
    time.sleep(frame_delay - elapsed)
```

- Keeps loop around 30 FPS.

---

### `hand_tracker.py` — Vision Pipeline

```python
# 1. Convert BGR (OpenCV) to RGB (MediaPipe)
rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
mp_img = mp_image.Image(image_format=mp_image.ImageFormat.SRGB, data=rgb)
```

- MediaPipe uses RGB; OpenCV uses BGR.

```python
# 2. Try GestureRecognizer first (pre-trained)
result = self.gesture_recognizer.recognize(mp_img)
# Maps: Closed_Fist→Rock, Victory→Scissors, Open_Palm→Paper
```

- Uses pre-trained classifier if confidence ≥ 0.5 (0.4 for Victory).

```python
# 3. Fallback: HandLandmarker + rule-based
result = self.landmarker.detect(mp_img)
landmarks = result.hand_landmarks[0]  # First hand
```

- Detects 21 landmarks per hand.
- Custom logic infers Rock/Paper/Scissors from finger states.

```python
# Finger "up" = tip farther from wrist than PIP, OR tip above PIP in Y
def finger_up(tip_idx, pip_idx, y_tol=0.04, dist_ratio=0.92):
    return (tip.y < pip.y + y_tol) or (_dist(wrist, tip) > _dist(wrist, pip) * dist_ratio)
```

- Index/middle use lenient thresholds (0.06, 0.88).
- Ring/pinky use stricter thresholds (0.02, 0.96) to reduce false positives.

---

### `game_logic.py` — Rules

```python
def determine_winner(player_move, ai_move):
    winning_pairs = [
        ("Rock", "Scissors"),
        ("Scissors", "Paper"),
        ("Paper", "Rock"),
    ]
    # Check each pair; return "Player", "AI", or "Draw"
```

- Implements standard Rock-Paper-Scissors rules.
- Returns winner string or `"Draw"`.

```python
def get_ai_move():
    return random.choice(GESTURES)  # ["Rock", "Paper", "Scissors"]
```

- Random choice each round.

---

### `gesture_detector.py` — Voting

```python
def get_stable_gesture(gesture_history):
    counts = Counter(gesture_history)
    most_common = counts.most_common(1)[0]
    # Require 2+ occurrences, or 40%+ in last 6 frames
```

- Majority voting over recent frames to reduce jitter.
- Favors recent detections.

---

### `ui_renderer.py` — Drawing

```python
# Semi-transparent overlay
overlay = frame.copy()
cv2.rectangle(overlay, (0, 0), (w, 70), COLORS["bg_dark"], -1)
cv2.addWeighted(overlay, 0.75, frame, 0.25, 0, frame)
```

- Draws dark bar and blends with frame for transparency.

```python
# Icon overlay with alpha mask
gray = cv2.cvtColor(icon, cv2.COLOR_BGR2GRAY)
_, mask = cv2.threshold(gray, 40, 255, cv2.THRESH_BINARY)
blended = (roi * (1 - mask_3ch) + icon * mask_3ch).astype(np.uint8)
```

- Grayscale + threshold for mask.
- Alpha-blends icon over region of interest.

---

### `assets.py` — Icons

```python
# Rock: circles and ellipse for fist
cv2.circle(img, (cx, cy), 40, (160, 140, 100), -1)
cv2.ellipse(img, (cx+30, cy+10), (14, 20), 25, 0, 360, ...)
```

- Uses OpenCV drawing: circles, ellipses, `fillConvexPoly`, rectangles.
- Icons are 120×120 BGR numpy arrays.

---

### `sounds.py` — Audio

```python
# Generate sine wave: amplitude * sin(2π * freq * t)
buf[:, 0] = (max_amplitude * np.sin(2 * np.pi * freq * samples)).astype(np.int16)
sound = pygame.sndarray.make_sound(buf)
```

- Builds mono 16-bit buffer.
- Optional decay envelope via `np.exp(-k * t)`.
- Pygame plays buffer as sound.

---

### `utils.py` — Config & Models

```python
# Download models on first run
urllib.request.urlretrieve(HAND_LANDMARKER_MODEL_URL, model_path)
```

- Hand landmarker: `hand_landmarker.task`
- Gesture recognizer: `gesture_recognizer.task`
- Both from Google storage, cached locally.

---

## Data Flow Summary

```text
Webcam Frame (BGR)
       │
       ├─► cv2.cvtColor → RGB
       │        │
       │        ├─► GestureRecognizer.recognize() → Closed_Fist / Victory / Open_Palm
       │        │
       │        └─► HandLandmarker.detect() → 21 landmarks
       │                 │
       │                 └─► Rule-based: finger_up counts → Rock / Paper / Scissors
       │
       └─► UIRenderer.render() → Draw overlays on frame
       │
       └─► cv2.imshow() → Display
```

---

## Model Files

| File | Size (approx) | Source |
|------|----------------|--------|
| `hand_landmarker.task` | ~3 MB | MediaPipe models |
| `gesture_recognizer.task` | ~8 MB | MediaPipe models |

Both are downloaded on first run via `utils.get_model_path()` and `get_gesture_recognizer_model_path()`.
