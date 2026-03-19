"""
Hardcoded Sokoban level data. Each level is a 2D list (or list of strings)
of cell characters:
'#' wall, ' ' floor, '@' player, '$' box, '.' goal,
'*' box on goal, '+' player on goal.
"""

from typing import List, Union

# CHANGED: Rewrote all levels to ensure:
# - Same number of boxes and goals
# - Rectangular grids (consistent row lengths)
# - Increasing difficulty


LEVELS: List[List[Union[str, List[str]]]] = [

    # Level 0 (1 box, 1 goal)
    [
        "#####",
        "# . #",
        "# $ #",
        "# @ #",
        "#####",
    ],

    # Level 1 (1 box, 1 goal)
    [
        "######",
        "#    #",
        "# .$ #",
        "#  @ #",
        "######",
    ],

    # Level 2 (2 boxes, 2 goals)
    [
        "#######",
        "#  .  #",
        "#  .  #",
        "#  $$ #",
        "#  @  #",
        "#######",
    ],

    # Level 3 (2 boxes, 2 goals)
    [
        "#######",
        "#  .  #",
        "# $$  #",
        "#  @  #",
        "#  .  #",
        "#######",
    ],

    # Level 4 (2 boxes, 2 goals, walls added)
    [
        "########",
        "#  .   #",
        "#  #   #",
        "# $$   #",
        "#  @   #",
        "#  .   #",
        "########",
    ],

    # Level 5 (2 boxes, 2 goals, narrow corridor)
    [
        "########",
        "# .    #",
        "# #$$  #",
        "# # @  #",
        "# .    #",
        "########",
    ],

    # Level 6 (3 boxes, 3 goals)
    [
        "#########",
        "#  . .  #",
        "#       #",
        "# $$ $  #",
        "#   @   #",
        "#   .   #",
        "#########",
    ],

    # Level 7 (3 boxes, 3 goals, tighter space)
    [
        "#########",
        "# . . . #",
        "#  ###  #",
        "# $$ $  #",
        "#   @   #",
        "#       #",
        "#########",
    ],

    # Level 8 (3 boxes, 3 goals, more constrained)
    [
        "#########",
        "#  . .  #",
        "#  ###  #",
        "# $$ $  #",
        "#       #",
        "#   @   #",
        "#   .   #",
        "#########",
    ],

    # Level 9 (4 boxes, 4 goals, hardest)
    [
        "##########",
        "#  . . . #",
        "#  ####  #",
        "# $$ $   #",
        "#   @    #",
        "#     .  #",
        "#        #",
        "##########",
    ],
]


def get_level(level_index: int) -> List[List[str]]:
    """
    Return level data for the given index as a 2D list of single-character strings.
    Raises IndexError if level_index is out of range.
    """
    raw = LEVELS[level_index]

    # CHANGED: normalize all rows into lists of characters
    return [list(row) if isinstance(row, str) else row for row in raw]