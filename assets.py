"""Generate gesture icon images for Rock, Paper, Scissors display."""

import cv2
import numpy as np
from typing import Dict

ICON_SIZE = 120


def _create_rock_icon() -> np.ndarray:
    """Stylized fist (rock) - blue accent."""
    img = np.zeros((ICON_SIZE, ICON_SIZE, 3), dtype=np.uint8)
    img[:] = (40, 42, 50)
    cx, cy = ICON_SIZE // 2, ICON_SIZE // 2 + 5
    cv2.circle(img, (cx, cy), 40, (160, 140, 100), -1)
    cv2.circle(img, (cx, cy), 40, (200, 180, 130), 3)
    cv2.ellipse(img, (cx + 30, cy + 10), (14, 20), 25, 0, 360, (140, 120, 90), -1)
    for dx in [-14, 0, 14]:
        cv2.circle(img, (cx + dx, cy - 25), 9, (170, 150, 110), -1)
        cv2.circle(img, (cx + dx, cy - 25), 9, (210, 190, 140), 2)
    return img


def _create_paper_icon() -> np.ndarray:
    """Stylized open palm (paper) - green accent."""
    img = np.zeros((ICON_SIZE, ICON_SIZE, 3), dtype=np.uint8)
    img[:] = (40, 42, 50)
    cx, cy = ICON_SIZE // 2, ICON_SIZE // 2
    pts = np.array([
        [cx - 35, cy + 22], [cx + 35, cy + 22],
        [cx + 30, cy - 18], [cx - 30, cy - 18]
    ], np.int32)
    cv2.fillConvexPoly(img, pts, (120, 150, 100))
    cv2.polylines(img, [pts], True, (150, 190, 130), 2)
    for i, w in enumerate([16, 14, 16, 14, 16]):
        x = cx - 30 + i * 15
        cv2.rectangle(img, (x - w // 2, cy - 52), (x + w // 2, cy - 20), (130, 165, 110), -1)
        cv2.rectangle(img, (x - w // 2, cy - 52), (x + w // 2, cy - 20), (160, 200, 140), 2)
    return img


def _create_scissors_icon() -> np.ndarray:
    """Stylized peace sign (scissors) - coral accent."""
    img = np.zeros((ICON_SIZE, ICON_SIZE, 3), dtype=np.uint8)
    img[:] = (40, 42, 50)
    cx, cy = ICON_SIZE // 2, ICON_SIZE // 2 + 5
    cv2.line(img, (cx - 24, cy + 30), (cx - 12, cy - 40), (100, 140, 200), 12)
    cv2.line(img, (cx + 24, cy + 30), (cx + 12, cy - 40), (100, 140, 200), 12)
    cv2.line(img, (cx - 24, cy + 30), (cx - 12, cy - 40), (130, 170, 230), 2)
    cv2.line(img, (cx + 24, cy + 30), (cx + 12, cy - 40), (130, 170, 230), 2)
    cv2.circle(img, (cx - 12, cy - 40), 7, (110, 150, 210), -1)
    cv2.circle(img, (cx + 12, cy - 40), 7, (110, 150, 210), -1)
    cv2.ellipse(img, (cx, cy + 14), (32, 20), 0, 0, 360, (90, 130, 180), -1)
    cv2.ellipse(img, (cx, cy + 14), (32, 20), 0, 0, 360, (130, 170, 230), 2)
    return img


def _create_placeholder_icon() -> np.ndarray:
    """Placeholder when gesture not yet detected."""
    img = np.zeros((ICON_SIZE, ICON_SIZE, 3), dtype=np.uint8)
    img[:] = (45, 47, 55)
    cv2.circle(img, (ICON_SIZE // 2, ICON_SIZE // 2), 42, (80, 85, 100), 3)
    cv2.putText(img, "?", (ICON_SIZE // 2 - 18, ICON_SIZE // 2 + 12),
                cv2.FONT_HERSHEY_SIMPLEX, 1.4, (120, 125, 145), 3, cv2.LINE_AA)
    return img


_icons: Dict[str, np.ndarray] = {}


def get_gesture_icon(gesture: str) -> np.ndarray:
    """Return the icon image for the given gesture. Cached."""
    global _icons
    if gesture in (".", "..", "...", "?"):
        return _create_placeholder_icon()
    if gesture not in _icons:
        if gesture == "Rock":
            _icons[gesture] = _create_rock_icon()
        elif gesture == "Paper":
            _icons[gesture] = _create_paper_icon()
        elif gesture == "Scissors":
            _icons[gesture] = _create_scissors_icon()
        else:
            _icons[gesture] = _create_placeholder_icon()
    return _icons[gesture].copy()
