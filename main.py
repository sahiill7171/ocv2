"""
Gesture Rock Paper Scissors AI - Main entry point.

Play Rock Paper Scissors against an AI using hand gestures detected via webcam.
Press SPACE to start each round. Best of 5 - first to 3 wins the match.
"""

import cv2
import time

from hand_tracker import HandTracker
from gesture_detector import get_stable_gesture
from game_logic import determine_winner, get_ai_move
from ui_renderer import UIRenderer
from utils import (
    COOLDOWN_TIME,
    GESTURE_CAPTURE_TIME,
    COUNTDOWN_DURATION,
    TARGET_FPS,
    BEST_OF_5_WINS,
)
from sounds import (
    play_countdown_beep,
    play_show_move,
    play_win,
    play_lose,
    play_draw,
    play_match_win,
    play_match_lose,
)


class GameState:
    WAITING = "waiting"
    COUNTDOWN = "countdown"
    CAPTURING = "capturing"
    RESULT = "result"
    COOLDOWN = "cooldown"
    MATCH_OVER = "match_over"


def main():
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Error: Could not open webcam")
        return

    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
    cap.set(cv2.CAP_PROP_FPS, 30)

    hand_tracker = HandTracker()
    ui = UIRenderer()

    state = GameState.WAITING
    player_score = 0
    ai_score = 0
    match_winner = None

    countdown_start = 0.0
    capture_start = 0.0
    cooldown_start = 0.0

    player_move = None
    ai_move = None
    winner = None
    gesture_history = []  # For stable gesture voting during capture

    countdown_phases = ["3", "2", "1", "SHOW MOVE"]
    last_countdown_phase = -1
    frame_delay = 1.0 / TARGET_FPS

    print("Gesture Rock Paper Scissors AI - Best of 5")
    print("Press SPACE to start a round, Q to quit")

    while True:
        loop_start = time.perf_counter()

        ret, frame = cap.read()
        if not ret:
            break

        frame = cv2.flip(frame, 1)

        result = hand_tracker.process_frame(frame)
        detected_gesture = result[1] if result else None

        if state == GameState.WAITING:
            ui.render(
                frame,
                player_score=player_score,
                ai_score=ai_score,
                detected_gesture=detected_gesture,
                match_winner=match_winner,
            )
            ui.render_waiting_message(
                frame,
                "Press SPACE to start round" if not match_winner else "Press SPACE to play again",
                match_winner=match_winner,
            )

        elif state == GameState.COUNTDOWN:
            elapsed = time.perf_counter() - countdown_start
            phase_idx = min(int(elapsed), len(countdown_phases) - 1)
            phase_progress = elapsed - int(elapsed)
            countdown_text = countdown_phases[phase_idx]

            if phase_idx != last_countdown_phase:
                last_countdown_phase = phase_idx
                if phase_idx < 3:
                    play_countdown_beep()
                else:
                    play_show_move()

            ui.render(
                frame,
                countdown_text=countdown_text,
                countdown_phase_progress=phase_progress,
                countdown_phase_index=phase_idx,
                player_score=player_score,
                ai_score=ai_score,
            )

            if elapsed >= COUNTDOWN_DURATION:
                state = GameState.CAPTURING
                capture_start = time.perf_counter()
                player_move = None
                ai_move = get_ai_move()  # Pick AI move at start - show it during capture
                winner = None
                gesture_history = []

        elif state == GameState.CAPTURING:
            elapsed = time.perf_counter() - capture_start

            if detected_gesture:
                gesture_history.append(detected_gesture)

            stable = get_stable_gesture(gesture_history)
            if stable:
                player_move = stable

            # Show BOTH player's gesture AND AI's gesture at the same time during capture
            display_player = player_move or detected_gesture
            ui.render(
                frame,
                countdown_text="SHOW MOVE!",
                countdown_phase_progress=0.5,
                countdown_phase_index=3,
                player_score=player_score,
                ai_score=ai_score,
                detected_gesture=detected_gesture,
                player_move=display_player,
                ai_move=ai_move,
            )

            if elapsed >= GESTURE_CAPTURE_TIME:
                if player_move is None:
                    player_move = gesture_history[-1] if gesture_history else "Rock"
                if player_move not in ("Rock", "Paper", "Scissors"):
                    player_move = "Rock"
                winner = determine_winner(player_move, ai_move)

                if winner == "Player":
                    player_score += 1
                    play_win()
                elif winner == "AI":
                    ai_score += 1
                    play_lose()
                else:
                    play_draw()

                if player_score >= BEST_OF_5_WINS or ai_score >= BEST_OF_5_WINS:
                    match_winner = "Player" if player_score >= BEST_OF_5_WINS else "AI"
                    if match_winner == "Player":
                        play_match_win()
                    else:
                        play_match_lose()
                    state = GameState.MATCH_OVER
                else:
                    state = GameState.RESULT
                    cooldown_start = time.perf_counter()

        elif state == GameState.RESULT:
            ui.render(
                frame,
                player_move=player_move,
                ai_move=ai_move,
                winner=winner,
                player_score=player_score,
                ai_score=ai_score,
            )

            elapsed = time.perf_counter() - cooldown_start
            if elapsed >= COOLDOWN_TIME:
                state = GameState.WAITING

        elif state == GameState.MATCH_OVER:
            ui.render(
                frame,
                player_move=player_move,
                ai_move=ai_move,
                winner=winner,
                player_score=player_score,
                ai_score=ai_score,
                match_winner=match_winner,
            )
            ui.render_waiting_message(frame, "Press SPACE to play again", match_winner=match_winner)

        key = cv2.waitKey(1) & 0xFF
        if key == ord("q") or key == ord("Q") or key == 27:
            break
        if key == ord(" "):
            if state == GameState.WAITING:
                state = GameState.COUNTDOWN
                countdown_start = time.perf_counter()
                last_countdown_phase = -1
            elif state == GameState.MATCH_OVER:
                state = GameState.WAITING
                player_score = 0
                ai_score = 0
                match_winner = None

        cv2.imshow("Gesture Rock Paper Scissors AI", frame)

        elapsed = time.perf_counter() - loop_start
        if elapsed < frame_delay:
            time.sleep(frame_delay - elapsed)

    cap.release()
    cv2.destroyAllWindows()
    hand_tracker.close()
    print("Game closed.")


if __name__ == "__main__":
    main()
