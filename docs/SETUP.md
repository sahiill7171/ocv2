# 🚀 Setup Guide — Gesture Rock Paper Scissors AI

## For Windows Users (GitHub clone → Run)

This guide explains how to set up and run the project on **Windows** after downloading or cloning it from GitHub.

---

## Prerequisites

| Requirement | Version | How to Check |
|-------------|---------|--------------|
| **Python** | 3.9 or higher | Open Command Prompt and run: `python --version` |
| **pip** | (comes with Python) | Run: `pip --version` |
| **Webcam** | Built-in or USB | Device should appear in Device Manager |
| **Git** (optional) | Any | Only if cloning via Git — run: `git --version` |

### Install Python (if needed)

1. Go to [python.org/downloads](https://www.python.org/downloads/)
2. Download **Python 3.11** or 3.12 for Windows
3. During installation, check **"Add Python to PATH"**
4. Run the installer

---

## Step 1: Get the Project

### Option A — Clone with Git

```bash
git clone https://github.com/YOUR_USERNAME/gesture-rps-ai.git
cd gesture-rps-ai
```

### Option B — Download ZIP

1. On the GitHub repo page, click the green **Code** button
2. Click **Download ZIP**
3. Save the file (e.g. to `Downloads`)
4. **Right-click** the ZIP file → **Extract All…**
5. Choose a location (e.g. `C:\Projects`) and click **Extract**
6. You’ll get a folder like `gesture-rps-ai` or `gesture-rps-ai-main`
7. Open it — you should see `main.py`, `requirements.txt`, `hand_tracker.py`, etc.
8. Remember this path — you’ll need it for the terminal

---

## Step 2: Open Terminal in the Project Folder

### If using VS Code

1. Open **Visual Studio Code**
2. **File** → **Open Folder**
3. Select the extracted `gesture-rps-ai` folder (the one containing `main.py`)
4. **Terminal** → **New Terminal** (or `` Ctrl+` ``)
5. The terminal will open with the project folder as the current directory

### If using Command Prompt or PowerShell

1. Press **Win + R**, type `cmd` or `powershell`, press Enter
2. Change to the project folder:
   ```bash
   cd C:\Users\YourName\Downloads\gesture-rps-ai-main
   ```
   (Use your actual path — right-click the folder in File Explorer → **Copy as path** to get it)

---

## Step 3: Create Virtual Environment (Optional but Recommended)

Creates an isolated environment so project dependencies don’t affect other Python projects.

```bash
python -m venv venv
```

Activate it:

```bash
venv\Scripts\activate
```

You should see `(venv)` at the start of the command line.

---

## Step 4: Install Dependencies

From the project folder (`gesture-rps-ai`), run:

```bash
pip install -r requirements.txt
```

This installs:

- **opencv-python** — webcam and image processing
- **mediapipe** — hand and gesture detection
- **numpy** — numerical operations
- **pygame** — sound effects

If you see permission or path errors, try:

```bash
pip install --user -r requirements.txt
```

To upgrade pip first:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

---

## Step 5: Run the Game

```bash
python main.py
```

**On first run:**

1. Two model files are downloaded (~11 MB total):
   - `hand_landmarker.task`
   - `gesture_recognizer.task`
2. A webcam window opens: **"Gesture Rock Paper Scissors AI"**
3. You should see your camera feed

---

## What Opens When You Run

| What | Description |
|------|-------------|
| **Terminal output** | Messages like "Downloading hand landmarker model...", "Model downloaded." |
| **Webcam window** | Full-screen game window showing your camera feed and UI |
| **Console log** | "Gesture Rock Paper Scissors AI - Best of 5" and "Press SPACE to start round, Q to quit" |

---

## Controls (Inside the Game Window)

| Key | Action |
|-----|--------|
| **SPACE** | Start a round / Play again after match |
| **Q** or **ESC** | Quit the game |

---

## Common Issues & Fixes

### 1. `python` or `pip` not found

- Reinstall Python and ensure **"Add Python to PATH"** is checked  
- Or use full path, e.g. `C:\Users\YourName\AppData\Local\Programs\Python\Python311\python.exe main.py`

### 2. Webcam not opening

- Check if another app is using the camera
- Ensure camera permissions in Windows: **Settings → Privacy → Camera**
- Try a different camera index in code: change `VideoCapture(0)` to `VideoCapture(1)` in `main.py`

### 3. `pip install` fails

```bash
# Upgrade pip
python -m pip install --upgrade pip

# Try again
pip install -r requirements.txt
```

### 4. Pygame or OpenCV installation errors

```bash
# Install packages one by one
pip install numpy
pip install opencv-python
pip install mediapipe
pip install pygame
```

### 5. Model download fails (no internet / firewall)

- Ensure you have internet on first run
- If behind a corporate firewall, download models manually:
  - `hand_landmarker.task`: [Link](https://storage.googleapis.com/mediapipe-models/hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task)
  - `gesture_recognizer.task`: [Link](https://storage.googleapis.com/mediapipe-models/gesture_recognizer/gesture_recognizer/float16/1/gesture_recognizer.task)
- Place both files in the project root folder (same folder as `main.py`)

### 6. Window closes immediately

- Run from terminal so you can see any error messages: `python main.py`
- If a DLL error appears, install [Microsoft Visual C++ Redistributable](https://aka.ms/vs/17/release/vc_redist.x64.exe)

---

## Quick Command Reference

```bash
# 1. Go to project folder (adjust path for your system)
#    Git clone:    cd path\to\gesture-rps-ai
#    ZIP extract:  cd path\to\gesture-rps-ai-main   (or gesture-rps-ai)
cd path\to\gesture-rps-ai

# 2. (Optional) Create and activate venv
python -m venv venv
venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the game
python main.py
```

**Tip for ZIP users:** In File Explorer, go to the project folder, click the address bar, copy the path, then in Command Prompt type `cd ` and paste the path (e.g. `cd "C:\Users\John\Downloads\gesture-rps-ai-main"`).

---

## Folder Structure After Setup

```
gesture-rps-ai/          (or gesture-rps-ai-main if from ZIP)
├── main.py
├── hand_tracker.py
├── gesture_detector.py
├── game_logic.py
├── ui_renderer.py
├── assets.py
├── sounds.py
├── utils.py
├── requirements.txt
├── hand_landmarker.task      ← Downloaded on first run
├── gesture_recognizer.task   ← Downloaded on first run
├── venv/                     ← If you created a venv
└── docs/
```

---

## System Requirements

| Component | Minimum |
|-----------|---------|
| **OS** | Windows 10 or later |
| **RAM** | 4 GB |
| **Camera** | 720p webcam (built-in or USB) |
| **Internet** | Required on first run (model download) |
| **Display** | 640×480 or higher |

---

**Next:** [User Guide — How to Play](04_USER_GUIDE.md)
