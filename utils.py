"""Utility functions for the Gesture Rock Paper Scissors AI game."""

import os
import urllib.request

# Constants
GESTURES = ["Rock", "Paper", "Scissors"]
COOLDOWN_TIME = 2.0  # seconds between rounds
GESTURE_CAPTURE_TIME = 2.0  # seconds to detect gesture
COUNTDOWN_DURATION = 4.0  # 3, 2, 1, SHOW MOVE (1 sec each)
TARGET_FPS = 30
BEST_OF_5_WINS = 3  # First to 3 wins the match

# Model URLs
HAND_LANDMARKER_MODEL_URL = (
    "https://storage.googleapis.com/mediapipe-models/hand_landmarker/"
    "hand_landmarker/float16/1/hand_landmarker.task"
)
GESTURE_RECOGNIZER_MODEL_URL = (
    "https://storage.googleapis.com/mediapipe-models/gesture_recognizer/"
    "gesture_recognizer/float16/1/gesture_recognizer.task"
)


def get_model_path() -> str:
    """Download hand landmarker model if needed and return local path."""
    project_dir = os.path.dirname(os.path.abspath(__file__))
    model_path = os.path.join(project_dir, "hand_landmarker.task")
    if not os.path.exists(model_path):
        print("Downloading hand landmarker model (first run only)...")
        urllib.request.urlretrieve(HAND_LANDMARKER_MODEL_URL, model_path)
        print("Model downloaded.")
    return model_path


def get_gesture_recognizer_model_path() -> str:
    """Download gesture recognizer model if needed and return local path."""
    project_dir = os.path.dirname(os.path.abspath(__file__))
    model_path = os.path.join(project_dir, "gesture_recognizer.task")
    if not os.path.exists(model_path):
        print("Downloading gesture recognizer model (first run only)...")
        urllib.request.urlretrieve(GESTURE_RECOGNIZER_MODEL_URL, model_path)
        print("Model downloaded.")
    return model_path
