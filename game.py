"""
Game logic for Sokoban: board state representation, move validation,
and win condition. All state is passed explicitly; no global mutable state.
"""

from typing import List, Tuple

# Type alias: (row, col) for grid positions
Position = Tuple[int, int]

# Board cell types (to be used with level data)
WALL = "#"
FLOOR = " "
PLAYER = "@"
BOX = "$"
GOAL = "."
BOX_ON_GOAL = "*"
PLAYER_ON_GOAL = "+"


def create_initial_state(level_data: List[List[str]]) -> dict:
    """
    Build initial game state from level data (2D grid of cell characters).
    Returns a dict with: grid, player_pos, box_positions, goal_positions.
    """
    # Stub: return minimal state so main loop can run; full parsing to be implemented
    return {
        "grid": level_data,
        "player_pos": (0, 0),
        "box_positions": [],
        "goal_positions": [],
    }


def get_player_position(state: dict) -> Position:
    """Return current (row, col) of the player."""
    pass  # Stub


def get_box_positions(state: dict) -> List[Position]:
    """Return list of (row, col) for all boxes."""
    pass  # Stub


def get_goal_positions(state: dict) -> List[Position]:
    """Return list of (row, col) for all goal cells."""
    pass  # Stub


def apply_move(state: dict, direction: str) -> dict:
    """
    Apply a move in the given direction (e.g. 'up', 'down', 'left', 'right').
    Returns a new state dict; does not mutate the input. Returns same state
    if move is invalid.
    """
    pass  # Stub


def is_valid_move(state: dict, direction: str) -> bool:
    """
    Check whether moving the player in direction is valid (no wall,
    or pushing one box to empty/goal). Does not modify state.
    """
    pass  # Stub


def check_win(state: dict) -> bool:
    """Return True if every goal has a box on it."""
    pass  # Stub
