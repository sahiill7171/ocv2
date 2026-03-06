"""Game logic for Rock Paper Scissors - winner determination and AI move."""

import random
from utils import GESTURES


def determine_winner(player_move: str, ai_move: str) -> str:
    """
    Determine the winner of a Rock Paper Scissors round.
    
    Rules:
    - Rock beats Scissors
    - Scissors beats Paper
    - Paper beats Rock
    
    Args:
        player_move: Player's gesture ("Rock", "Paper", or "Scissors")
        ai_move: AI's gesture
        
    Returns:
        "Player", "AI", or "Draw"
    """
    if player_move is None or ai_move is None:
        return "Draw"
    
    player_move = player_move.strip()
    ai_move = ai_move.strip()
    
    if player_move == ai_move:
        return "Draw"
    
    winning_pairs = [
        ("Rock", "Scissors"),
        ("Scissors", "Paper"),
        ("Paper", "Rock"),
    ]
    
    for winner, loser in winning_pairs:
        if player_move == winner and ai_move == loser:
            return "Player"
        if ai_move == winner and player_move == loser:
            return "AI"
    
    return "Draw"


def get_ai_move() -> str:
    """Select a random move for the AI opponent."""
    return random.choice(GESTURES)
