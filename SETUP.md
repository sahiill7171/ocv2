# 🚀 Setup Guide — Gesture Rock Paper Scissors AI

Quick setup for **Windows** after cloning or downloading from GitHub.

---

## Prerequisites

- **Python 3.9+** — [Download](https://www.python.org/downloads/) (check "Add Python to PATH")
- **Webcam** — Built-in or USB
- **VS Code** (optional) — For editing and running in the terminal

---

## Quick Start

### 1. Get the project

**Option A — Clone with Git**

```bash
git clone https://github.com/YOUR_USERNAME/gesture-rps-ai.git
cd gesture-rps-ai
```

**Option B — Download ZIP**

1. On GitHub, click **Code** (green button) → **Download ZIP**
2. Save the ZIP file (e.g. to `Downloads`)
3. **Right-click** the ZIP → **Extract All**
4. Choose a folder (e.g. `C:\Projects`) and extract
5. You’ll get a folder named `gesture-rps-ai` (or `gesture-rps-ai-main`)
6. Open that folder — you should see `main.py`, `requirements.txt`, etc.

### 2. Open terminal in the project folder

**In VS Code:** Open the project folder (**File → Open Folder**), then **Terminal → New Terminal** (or `Ctrl+\``).

**Without VS Code:** Open **Command Prompt** or **PowerShell** and run:
```bash
cd path\to\gesture-rps-ai
```
(Replace `path\to\gesture-rps-ai` with the actual path, e.g. `C:\Users\YourName\Downloads\gesture-rps-ai-main`)

### 3. (Optional) Create virtual environment

```bash
python -m venv venv
venv\Scripts\activate
```

### 4. Install libraries

```bash
pip install -r requirements.txt
```

This installs: **opencv-python**, **mediapipe**, **numpy**, **pygame**

### 5. Run the game

```bash
python main.py
```

---

## What happens

- **First run:** Downloads 2 model files (~11 MB). Needs internet.
- **Window opens:** Webcam feed with game UI.
- **Controls:** **SPACE** to start, **Q** to quit.

---

## Troubleshooting

| Issue | Fix |
|-------|-----|
| `python` not found | Reinstall Python, check "Add to PATH" |
| Webcam not opening | Close other apps using camera; check Windows camera privacy settings |
| `pip install` fails | Run `python -m pip install --upgrade pip` then try again |
| Window closes instantly | Run `python main.py` from terminal to see error messages |

---

For detailed setup, troubleshooting, and manual model download, see **[docs/SETUP.md](docs/SETUP.md)**.
