"""
Game logic for Sokoban: board state representation, move validation,
and win condition. All state is passed explicitly; no global mutable state.
"""

from typing import List, Tuple

# Type alias: (row, col) for grid positions
Position = Tuple[int, int]

# Board cell types
WALL = "#"
FLOOR = " "
PLAYER = "@"
BOX = "$"
GOAL = "."
BOX_ON_GOAL = "*"
PLAYER_ON_GOAL = "+"


def create_initial_state(level_data: List[List[str]]) -> dict:
    """Parse level_data to store player, boxes, goals."""
    player_pos = None
    box_positions = []
    goal_positions = []

    for r, row in enumerate(level_data):
        for c, cell in enumerate(row):
            if cell == PLAYER or cell == PLAYER_ON_GOAL:
                player_pos = (r, c)
            if cell == BOX or cell == BOX_ON_GOAL:
                box_positions.append((r, c))
            if cell == GOAL or cell == PLAYER_ON_GOAL or cell == BOX_ON_GOAL:
                goal_positions.append((r, c))

    return {
        "grid": level_data,
        "player_pos": player_pos,
        "box_positions": box_positions,
        "goal_positions": goal_positions
    }


def get_player_position(state: dict) -> Position:
    return state["player_pos"]  # CHANGED


def get_box_positions(state: dict) -> List[Position]:
    return state["box_positions"]  # CHANGED


def get_goal_positions(state: dict) -> List[Position]:
    return state["goal_positions"]  # CHANGED


# CHANGED: Fully implement player movement + box pushing
def apply_move(state: dict, direction: str) -> dict:
    r, c = state["player_pos"]
    dr, dc = 0, 0
    if direction == "up":
        dr = -1
    elif direction == "down":
        dr = 1
    elif direction == "left":
        dc = -1
    elif direction == "right":
        dc = 1

    new_r, new_c = r + dr, c + dc
    new_pos = (new_r, new_c)

    # copy state so we don’t mutate original
    new_state = state.copy()
    new_state["box_positions"] = state["box_positions"].copy()

    # Check if player is moving into a box
    if new_pos in state["box_positions"]:
        # calculate box’s new position
        box_new_r, box_new_c = new_r + dr, new_c + dc
        box_new_pos = (box_new_r, box_new_c)

        # CHANGED: move box only if new position is free and not a wall or another box
        if (state["grid"][box_new_r][box_new_c] != WALL) and (box_new_pos not in state["box_positions"]):
            # push box
            new_state["box_positions"].remove(new_pos)
            new_state["box_positions"].append(box_new_pos)
            # move player into box's old position
            new_state["player_pos"] = new_pos
        else:
            # cannot move: blocked by wall or another box
            pass
    else:
        # no box in new position, move if not a wall
        if state["grid"][new_r][new_c] != WALL:
            new_state["player_pos"] = new_pos

    return new_state


# CHANGED: optional, can implement later if needed
def is_valid_move(state: dict, direction: str) -> bool:
    return True


# CHANGED: win check when all goals have boxes
def check_win(state: dict) -> bool:
    return all(pos in state["box_positions"] for pos in state["goal_positions"])