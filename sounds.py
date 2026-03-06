"""Sound effects for the game. Uses pygame.mixer for cross-platform audio."""

import os
import sys

_sounds_loaded = False


def _init_sounds():
    global _sounds_loaded
    if _sounds_loaded:
        return True
    try:
        import pygame
        pygame.mixer.init(frequency=22050, size=-16, channels=1, buffer=512)
        _sounds_loaded = True
        return True
    except Exception:
        return False


def _generate_beep(freq: int, duration_ms: int, volume: float = 0.5):
    """Generate a simple beep using numpy and pygame."""
    try:
        import pygame
        import numpy as np
        sample_rate = 22050
        n_samples = int(round(duration_ms * sample_rate / 1000))
        buf = np.zeros((n_samples, 1), dtype=np.int16)
        max_amplitude = 32767 * volume
        samples = np.linspace(0, duration_ms / 1000, n_samples, endpoint=False)
        buf[:, 0] = (max_amplitude * np.sin(2 * np.pi * freq * samples)).astype(np.int16)
        sound = pygame.sndarray.make_sound(buf)
        return sound
    except Exception:
        return None


def play_countdown_beep():
    """Play a short beep for countdown (3, 2, 1)."""
    if not _init_sounds():
        return
    try:
        s = _generate_beep(880, 150, 0.4)
        if s:
            s.play()
    except Exception:
        pass


def play_show_move():
    """Play a distinctive tone for 'SHOW MOVE'."""
    if not _init_sounds():
        return
    try:
        s = _generate_beep(660, 200, 0.5)
        if s:
            s.play()
    except Exception:
        pass


def play_win():
    """Play victory sound."""
    if not _init_sounds():
        return
    try:
        import pygame
        import numpy as np
        sr = 22050
        duration = 0.4
        n = int(sr * duration)
        buf = np.zeros((n, 1), dtype=np.int16)
        t = np.linspace(0, duration, n, endpoint=False)
        buf[:, 0] = (8000 * np.sin(2 * np.pi * 523 * t) * np.exp(-2 * t)).astype(np.int16)
        buf[:, 0] += (6000 * np.sin(2 * np.pi * 659 * t) * np.exp(-2 * t)).astype(np.int16)
        buf[:, 0] += (4000 * np.sin(2 * np.pi * 784 * t) * np.exp(-2 * t)).astype(np.int16)
        s = pygame.sndarray.make_sound(buf)
        s.play()
    except Exception:
        pass


def play_lose():
    """Play defeat sound."""
    if not _init_sounds():
        return
    try:
        import pygame
        import numpy as np
        sr = 22050
        duration = 0.35
        n = int(sr * duration)
        buf = np.zeros((n, 1), dtype=np.int16)
        t = np.linspace(0, duration, n, endpoint=False)
        buf[:, 0] = (6000 * np.sin(2 * np.pi * 200 * t) * np.exp(-3 * t)).astype(np.int16)
        s = pygame.sndarray.make_sound(buf)
        s.play()
    except Exception:
        pass


def play_draw():
    """Play draw/tie sound."""
    if not _init_sounds():
        return
    try:
        s = _generate_beep(400, 120, 0.3)
        if s:
            s.play()
    except Exception:
        pass


def play_match_win():
    """Play sound when player wins the best-of-5 match."""
    if not _init_sounds():
        return
    try:
        import pygame
        import numpy as np
        sr = 22050
        buf_list = []
        for freq in [523, 659, 784, 1047]:
            n = int(sr * 0.15)
            t = np.linspace(0, 0.15, n, endpoint=False)
            b = (6000 * np.sin(2 * np.pi * freq * t) * np.exp(-4 * t)).astype(np.int16)
            buf_list.append(b)
        buf = np.concatenate(buf_list).reshape(-1, 1)
        s = pygame.sndarray.make_sound(buf)
        s.play()
    except Exception:
        pass


def play_match_lose():
    """Play sound when AI wins the best-of-5 match."""
    if not _init_sounds():
        return
    try:
        import pygame
        import numpy as np
        sr = 22050
        duration = 0.5
        n = int(sr * duration)
        buf = np.zeros((n, 1), dtype=np.int16)
        t = np.linspace(0, duration, n, endpoint=False)
        buf[:, 0] = (5000 * np.sin(2 * np.pi * 150 * t) * np.exp(-2 * t)).astype(np.int16)
        s = pygame.sndarray.make_sound(buf)
        s.play()
    except Exception:
        pass
