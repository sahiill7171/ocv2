"""UI rendering - displays game elements on the webcam feed."""

import cv2
import numpy as np
import math
from typing import Optional

from assets import get_gesture_icon, ICON_SIZE
from utils import BEST_OF_5_WINS


# Color palette - dark modern theme
COLORS = {
    "bg_dark": (25, 28, 35),
    "bg_panel": (40, 44, 55),
    "bg_card": (35, 40, 52),
    "accent_player": (100, 180, 255),   # Blue
    "accent_ai": (255, 120, 100),      # Coral
    "accent_gold": (0, 180, 255),     # Gold/amber (BGR)
    "text_primary": (255, 255, 255),
    "text_muted": (180, 185, 200),
    "win": (80, 220, 120),
    "lose": (80, 90, 255),
    "draw": (180, 180, 190),
}


def _rounded_rect(frame: np.ndarray, pt1: tuple, pt2: tuple, color: tuple, thickness: int = -1):
    """Draw a filled rectangle (with optional border via separate call)."""
    cv2.rectangle(frame, pt1, pt2, color, thickness)


def _draw_text_centered(frame: np.ndarray, text: str, cx: int, cy: int, font_scale: float, color: tuple, thickness: int = 2):
    """Draw text centered at (cx, cy)."""
    (tw, th), _ = cv2.getTextSize(text, cv2.FONT_HERSHEY_SIMPLEX, font_scale, thickness)
    x, y = cx - tw // 2, cy + th // 2
    cv2.putText(frame, text, (x, y), cv2.FONT_HERSHEY_SIMPLEX, font_scale, color, thickness, cv2.LINE_AA)


class UIRenderer:
    """Renders game UI on the webcam frame."""

    def __init__(self):
        self.font = cv2.FONT_HERSHEY_SIMPLEX
        self.font_bold = cv2.FONT_HERSHEY_DUPLEX

    def _draw_animated_countdown(
        self, frame: np.ndarray, text: str, phase_progress: float, phase_index: int
    ) -> None:
        """Draw countdown with pulse and ring effect."""
        h, w = frame.shape[:2]
        scale = 0.92 + 0.16 * math.sin(phase_progress * math.pi * 2)
        font_scale = 3.2 * scale
        thickness = max(2, int(5 * scale))

        colors = [
            (100, 200, 255),  # 3 - cyan
            (100, 255, 200),  # 2 - mint
            (150, 255, 150),  # 1 - green
            (80, 220, 255),   # SHOW MOVE - gold
        ]
        color = colors[min(phase_index, 3)]

        # Glow ring behind
        ring_radius = int(80 * scale)
        overlay = frame.copy()
        cv2.circle(overlay, (w // 2, h // 2), ring_radius + 8, (color[0] // 3, color[1] // 3, color[2] // 3), 12)
        cv2.addWeighted(overlay, 0.5, frame, 0.5, 0, frame)
        cv2.circle(frame, (w // 2, h // 2), ring_radius, color, 4)

        # Text
        cx, cy = w // 2, h // 2
        _draw_text_centered(frame, text, cx, cy, font_scale, color, thickness)

    def _overlay_icon(self, frame: np.ndarray, icon: np.ndarray, x: int, y: int, size: int, border_color: tuple = None) -> None:
        """Overlay icon with optional colored border."""
        icon = cv2.resize(icon, (size, size))
        h, w = frame.shape[:2]
        if x < 0 or y < 0 or x + size > w or y + size > h:
            return
        roi = frame[y:y + size, x:x + size]
        gray = cv2.cvtColor(icon, cv2.COLOR_BGR2GRAY)
        _, mask = cv2.threshold(gray, 40, 255, cv2.THRESH_BINARY)
        mask = cv2.GaussianBlur(mask, (3, 3), 0)
        mask_3ch = cv2.cvtColor(mask, cv2.COLOR_GRAY2BGR) / 255.0
        blended = (roi * (1 - mask_3ch) + icon * mask_3ch).astype(np.uint8)
        frame[y:y + size, x:x + size] = blended
        if border_color:
            cv2.rectangle(frame, (x, y), (x + size, y + size), border_color, 3)

    def _render_vs_panel(
        self, frame: np.ndarray, player_move: str, ai_move: str, winner: Optional[str]
    ) -> None:
        """Render YOU vs AI with card-style layout."""
        h, w = frame.shape[:2]
        icon_size = 110
        card_pad = 20
        gap = 35
        center_y = h // 2

        total_w = (icon_size + card_pad * 2) * 2 + gap + 70
        start_x = (w - total_w) // 2

        # Left card - YOU
        lx1, ly1 = start_x, center_y - icon_size // 2 - card_pad - 20
        lx2, ly2 = start_x + icon_size + card_pad * 2, center_y + icon_size // 2 + card_pad + 35
        player_color = COLORS["win"] if winner == "Player" else COLORS["accent_player"]
        _rounded_rect(frame, (lx1, ly1), (lx2, ly2), COLORS["bg_card"], -1)
        cv2.rectangle(frame, (lx1, ly1), (lx2, ly2), player_color, 2)
        self._overlay_icon(frame, get_gesture_icon(player_move), start_x + card_pad, center_y - icon_size // 2, icon_size, player_color)
        player_label = "Show your move!" if player_move in (".", "..", "...") else player_move
        _draw_text_centered(frame, "YOU", start_x + card_pad + icon_size // 2, ly1 + 18, 0.6, COLORS["accent_player"], 2)
        _draw_text_centered(frame, player_label, start_x + card_pad + icon_size // 2, ly2 - 12, 0.55, COLORS["text_muted"], 2)

        # VS badge
        vs_x = start_x + icon_size + card_pad * 2 + gap // 2 + 15
        vs_y = center_y
        cv2.circle(frame, (vs_x, vs_y), 28, COLORS["bg_panel"], -1)
        cv2.circle(frame, (vs_x, vs_y), 28, COLORS["accent_gold"], 2)
        _draw_text_centered(frame, "VS", vs_x, vs_y, 0.8, COLORS["accent_gold"], 2)

        # Right card - AI
        rx1 = start_x + icon_size + card_pad * 2 + gap + 70
        ai_color = COLORS["lose"] if winner == "AI" else COLORS["accent_ai"]
        _rounded_rect(frame, (rx1, ly1), (rx1 + icon_size + card_pad * 2, ly2), COLORS["bg_card"], -1)
        cv2.rectangle(frame, (rx1, ly1), (rx1 + icon_size + card_pad * 2, ly2), ai_color, 2)
        self._overlay_icon(frame, get_gesture_icon(ai_move), rx1 + card_pad, center_y - icon_size // 2, icon_size, ai_color)
        _draw_text_centered(frame, "AI", rx1 + card_pad + icon_size // 2, ly1 + 18, 0.6, COLORS["accent_ai"], 2)
        _draw_text_centered(frame, ai_move, rx1 + card_pad + icon_size // 2, ly2 - 12, 0.55, COLORS["text_muted"], 2)

        # Winner banner
        if winner:
            color = COLORS["win"] if winner == "Player" else COLORS["lose"] if winner == "AI" else COLORS["draw"]
            text = f"Winner: {winner}" if winner != "Draw" else "Draw!"
            (tw, th), _ = cv2.getTextSize(text, self.font, 1.1, 3)
            bx = (w - tw - 30) // 2
            by = ly2 + 40
            _rounded_rect(frame, (bx, by - th - 10), (bx + tw + 30, by + 15), COLORS["bg_panel"], -1)
            cv2.rectangle(frame, (bx, by - th - 10), (bx + tw + 30, by + 15), color, 2)
            _draw_text_centered(frame, text, w // 2, by, 1.1, color, 3)

    def render(
        self,
        frame: np.ndarray,
        *,
        game_title: str = "Rock Paper Scissors AI",
        countdown_text: Optional[str] = None,
        countdown_phase_progress: float = 0.0,
        countdown_phase_index: int = 0,
        player_move: Optional[str] = None,
        ai_move: Optional[str] = None,
        winner: Optional[str] = None,
        player_score: int = 0,
        ai_score: int = 0,
        detected_gesture: Optional[str] = None,
        match_winner: Optional[str] = None,
        is_best_of_5: bool = True,
    ) -> np.ndarray:
        h, w = frame.shape[:2]

        # Title bar - gradient-like dark bar
        overlay = frame.copy()
        cv2.rectangle(overlay, (0, 0), (w, 70), COLORS["bg_dark"], -1)
        cv2.line(overlay, (0, 70), (w, 70), COLORS["accent_gold"], 2)
        cv2.addWeighted(overlay, 0.75, frame, 0.25, 0, frame)

        title = f"{game_title}  •  Best of {BEST_OF_5_WINS}" if is_best_of_5 else game_title
        (tw, th), _ = cv2.getTextSize(title, self.font_bold, 1.0, 2)
        cv2.putText(frame, title, ((w - tw) // 2, 48), self.font_bold, 1.0, COLORS["text_primary"], 2, cv2.LINE_AA)

        # Match winner banner - celebratory
        if match_winner:
            msg = f"  {match_winner} WINS THE MATCH!  "
            (tw, th), _ = cv2.getTextSize(msg, self.font, 1.2, 3)
            bx, by = (w - tw - 60) // 2, h // 2 - 50
            _rounded_rect(frame, (bx, by), (bx + tw + 60, by + th + 30), COLORS["win"], -1)
            cv2.rectangle(frame, (bx, by), (bx + tw + 60, by + th + 30), (150, 255, 180), 3)
            _draw_text_centered(frame, msg.strip(), w // 2, by + th // 2 + 15, 1.2, (255, 255, 255), 3)
            hint = "Press SPACE to play again"
            (hw, hh), _ = cv2.getTextSize(hint, self.font, 0.7, 2)
            cv2.putText(frame, hint, ((w - hw) // 2, by + th + 50), self.font, 0.7, COLORS["text_muted"], 2, cv2.LINE_AA)

        elif countdown_text:
            self._draw_animated_countdown(frame, countdown_text, countdown_phase_progress, countdown_phase_index)

        # YOU vs AI panel
        if ai_move and not match_winner:
            p_move = player_move or detected_gesture or "..."
            self._render_vs_panel(frame, p_move, ai_move, winner)

        # Scoreboard - pill style
        score_h = 50
        score_y = h - score_h
        overlay = frame.copy()
        cv2.rectangle(overlay, (0, score_y), (w, h), COLORS["bg_dark"], -1)
        cv2.line(overlay, (0, score_y), (w, score_y), COLORS["accent_gold"], 1)
        cv2.addWeighted(overlay, 0.8, frame, 0.2, 0, frame)

        score_text = f"YOU  {player_score}   :   {ai_score}  AI"
        (sw, sh), _ = cv2.getTextSize(score_text, self.font, 1.0, 2)
        cx = w // 2
        cv2.putText(frame, "YOU", (cx - sw // 2 - 60, score_y + 34), self.font, 0.8, COLORS["accent_player"], 2, cv2.LINE_AA)
        cv2.putText(frame, f"{player_score}", (cx - 45, score_y + 34), self.font, 1.0, COLORS["text_primary"], 2, cv2.LINE_AA)
        cv2.putText(frame, ":", (cx - 8, score_y + 34), self.font, 1.0, COLORS["text_muted"], 2, cv2.LINE_AA)
        cv2.putText(frame, f"{ai_score}", (cx + 15, score_y + 34), self.font, 1.0, COLORS["text_primary"], 2, cv2.LINE_AA)
        cv2.putText(frame, "AI", (cx + 55, score_y + 34), self.font, 0.8, COLORS["accent_ai"], 2, cv2.LINE_AA)

        return frame

    def render_waiting_message(
        self, frame: np.ndarray, message: str = "Press SPACE to start round", match_winner: Optional[str] = None
    ) -> np.ndarray:
        """Draw the waiting prompt."""
        h, w = frame.shape[:2]
        if match_winner:
            message = "Press SPACE to play again"
        (tw, th), _ = cv2.getTextSize(message, self.font, 0.9, 2)
        cx, cy = w // 2, h // 2 + 70
        # Subtle pill background
        pad_x, pad_y = 25, 12
        _rounded_rect(frame, (cx - tw // 2 - pad_x, cy - th - pad_y), (cx + tw // 2 + pad_x, cy + pad_y), COLORS["bg_panel"], -1)
        cv2.rectangle(frame, (cx - tw // 2 - pad_x, cy - th - pad_y), (cx + tw // 2 + pad_x, cy + pad_y), COLORS["accent_gold"], 2)
        _draw_text_centered(frame, message, cx, cy, 0.9, COLORS["accent_gold"], 2)
        return frame
