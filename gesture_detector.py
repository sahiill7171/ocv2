"""
Gesture detection utilities - stable gesture voting.
"""

from collections import Counter


def get_stable_gesture(gesture_history: list[str]) -> str | None:
    """Majority vote over recent detections. Favors recent consensus."""
    if not gesture_history:
        return None
    counts = Counter(gesture_history)
    most_common = counts.most_common(1)[0]
    gesture, count = most_common[0], most_common[1]
    total = len(gesture_history)
    # Need at least 2 of same gesture
    if count >= 2 and count >= total * 0.3:
        return gesture
    if total >= 6 and count >= total * 0.4:
        return gesture
    recent = gesture_history[-6:]
    if len(recent) >= 3:
        rc = Counter(recent).most_common(1)[0]
        if rc[1] >= 2 and rc[1] >= len(recent) * 0.4:
            return rc[0]
    return None
