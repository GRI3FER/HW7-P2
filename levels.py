"""
Hardcoded Sokoban level data. Each level is a 2D list (or list of strings)
of cell characters: '#' wall, ' ' floor, '@' player, '$' box, '.' goal,
'*' box on goal, '+' player on goal.
"""

from typing import List, Union

# Level data: list of levels, each level is list of rows (strings or lists of chars)
LEVELS: List[List[Union[str, List[str]]]] = [
    # Level 0: simple 2D list of strings (one string per row)
    [
        "######",
        "#.  #",
        "# $ #",
        "#  @#",
        "######",
    ],
    # Level 1: another example
    [
        "  ####",
        "##.  #",
        "#  $ #",
        "#   @#",
        "######",
    ],
]


def get_level(level_index: int) -> List[List[str]]:
    """
    Return level data for the given index as a 2D list of single-character
    strings. Raises IndexError if level_index is out of range.
    """
    raw = LEVELS[level_index]
    # Normalize to list of lists of single chars
    return [list(row) if isinstance(row, str) else row for row in raw]
