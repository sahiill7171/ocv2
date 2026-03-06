"""
Hand tracking and gesture recognition.

Uses MediaPipe GestureRecognizer (pre-trained) as primary, with
HandLandmarker + rule-based fallback.
"""

import cv2
import math
from typing import Optional
from dataclasses import dataclass

from mediapipe.tasks import python
from mediapipe.tasks.python import vision
from mediapipe.tasks.python.vision.core import image as mp_image

from utils import get_model_path, get_gesture_recognizer_model_path

THUMB_TIP, INDEX_TIP, INDEX_PIP, INDEX_MCP = 4, 8, 6, 5
MIDDLE_TIP, MIDDLE_PIP, MIDDLE_MCP = 12, 10, 9
RING_TIP, RING_PIP, RING_MCP = 16, 14, 13
PINKY_TIP, PINKY_PIP, PINKY_MCP = 20, 18, 17
WRIST = 0


def _dist(lm1, lm2) -> float:
    return math.sqrt((lm1.x - lm2.x) ** 2 + (lm1.y - lm2.y) ** 2)


@dataclass
class FingerPositions:
    thumb_tip: tuple
    index_tip: tuple
    middle_tip: tuple
    ring_tip: tuple
    pinky_tip: tuple
    fingers_up: list


# GestureRecognizer -> RPS mapping
GESTURE_MAP = {
    "Closed_Fist": "Rock",
    "Open_Palm": "Paper",
    "Victory": "Scissors",
}


def _landmarks_to_gesture(landmarks, wrist) -> Optional[str]:
    """
    Rule-based: Rock/Paper/Scissors from landmark finger state.
    Scissors-friendly: lenient thresholds for index/middle, strict for ring/pinky.
    """
    def up(tip_idx, pip_idx, y_tol=0.04, dist_ratio=0.92):
        tip, pip = landmarks[tip_idx], landmarks[pip_idx]
        return (tip.y < pip.y + y_tol) or (_dist(wrist, tip) > _dist(wrist, pip) * dist_ratio)

    # Index & middle: lenient (scissors relies on these)
    idx_up = up(INDEX_TIP, INDEX_PIP, y_tol=0.06, dist_ratio=0.88)
    mid_up = up(MIDDLE_TIP, MIDDLE_PIP, y_tol=0.06, dist_ratio=0.88)
    # Ring & pinky: strict (reduce false "up" so scissors isn't blocked)
    ring_up = up(RING_TIP, RING_PIP, y_tol=0.02, dist_ratio=0.96)
    pink_up = up(PINKY_TIP, PINKY_PIP, y_tol=0.02, dist_ratio=0.96)

    four = sum([idx_up, mid_up, ring_up, pink_up])

    if four <= 1:
        return "Rock"
    # Scissors: index+middle up, ring+pinky down (or at most one barely up)
    if idx_up and mid_up and four <= 2:
        return "Scissors"
    if four >= 4 or (four == 3 and idx_up and mid_up and ring_up):
        return "Paper"
    return None


class HandTracker:
    def __init__(self, use_gesture_recognizer: bool = True):
        model_path = get_model_path()
        opts = vision.HandLandmarkerOptions(
            base_options=python.BaseOptions(model_asset_path=model_path),
            num_hands=1,
            min_hand_detection_confidence=0.5,
            min_hand_presence_confidence=0.5,
            min_tracking_confidence=0.5,
        )
        self.landmarker = vision.HandLandmarker.create_from_options(opts)

        self.gesture_recognizer = None
        if use_gesture_recognizer:
            try:
                gr_path = get_gesture_recognizer_model_path()
                gr_opts = vision.GestureRecognizerOptions(
                    base_options=python.BaseOptions(model_asset_path=gr_path)
                )
                self.gesture_recognizer = vision.GestureRecognizer.create_from_options(gr_opts)
            except Exception:
                pass

    def process_frame(self, frame) -> Optional[tuple[FingerPositions, str]]:
        """
        Returns (FingerPositions, gesture) or None.
        gesture is "Rock", "Paper", "Scissors" or None.
        """
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        h, w = frame.shape[:2]
        mp_img = mp_image.Image(image_format=mp_image.ImageFormat.SRGB, data=rgb)

        gesture_from_gr = None
        if self.gesture_recognizer:
            try:
                result = self.gesture_recognizer.recognize(mp_img)
                if result.gestures and result.gestures[0]:
                    top = result.gestures[0][0]
                    name = (top.category_name or "").strip()
                    score = top.score or 0
                    # Lower threshold for Victory (scissors) - often trickier to detect
                    min_conf = 0.4 if name == "Victory" else 0.5
                    if score >= min_conf and name in GESTURE_MAP:
                        gesture_from_gr = GESTURE_MAP[name]
            except Exception:
                pass

        result = self.landmarker.detect(mp_img)
        if not result.hand_landmarks:
            return None

        landmarks = result.hand_landmarks[0]
        wrist = landmarks[WRIST]

        def finger_up(tip_idx, pip_idx, y_tol=0.04, dist_ratio=0.92):
            tip, pip = landmarks[tip_idx], landmarks[pip_idx]
            return (tip.y < pip.y + y_tol) or (_dist(wrist, tip) > _dist(wrist, pip) * dist_ratio)

        thumb_up = _dist(wrist, landmarks[THUMB_TIP]) > _dist(wrist, landmarks[3]) * 1.05
        fingers_up = [
            thumb_up,
            finger_up(INDEX_TIP, INDEX_PIP, 0.06, 0.88),   # lenient for scissors
            finger_up(MIDDLE_TIP, MIDDLE_PIP, 0.06, 0.88),
            finger_up(RING_TIP, RING_PIP, 0.02, 0.96),     # strict
            finger_up(PINKY_TIP, PINKY_PIP, 0.02, 0.96),
        ]

        def xy(i):
            lm = landmarks[i]
            return (lm.x * w, lm.y * h)

        fp = FingerPositions(
            thumb_tip=xy(THUMB_TIP),
            index_tip=xy(INDEX_TIP),
            middle_tip=xy(MIDDLE_TIP),
            ring_tip=xy(RING_TIP),
            pinky_tip=xy(PINKY_TIP),
            fingers_up=fingers_up,
        )

        gesture_from_lm = _landmarks_to_gesture(landmarks, wrist)

        gesture = gesture_from_gr or gesture_from_lm
        return (fp, gesture) if gesture else (fp, None)

    def close(self):
        self.landmarker.close()
        if self.gesture_recognizer:
            self.gesture_recognizer.close()


