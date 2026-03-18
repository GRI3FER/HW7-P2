"""
Pygame display layer for Sokoban. Handles window setup, drawing the grid,
player, boxes, and goals. No game logic; only rendering based on state.
"""

import pygame


# Default window size (cells × cell_size; can be derived from level later)
SCREEN_WIDTH = 640
SCREEN_HEIGHT = 480


def init_display() -> tuple:
    """
    Initialize pygame display and clock. Returns (screen, clock).
    Call once at game start.
    """
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    return screen, clock


def draw_game(screen: pygame.Surface, state: dict) -> None:
    """
    Draw the full game: grid background, goals, boxes, then player.
    Uses state keys: grid, player_pos, box_positions, goal_positions.
    """
    # Stub: clear screen so window is visible; full drawing to be implemented
    screen.fill((30, 30, 30))


def draw_grid(screen: pygame.Surface, state: dict) -> None:
    """Draw the board grid (walls and floor) from state['grid']."""
    pass  # Stub: to be implemented


def draw_goals(screen: pygame.Surface, goal_positions: list) -> None:
    """Draw goal cells at the given (row, col) positions."""
    pass  # Stub: to be implemented


def draw_boxes(screen: pygame.Surface, box_positions: list) -> None:
    """Draw boxes at the given (row, col) positions."""
    pass  # Stub: to be implemented


def draw_player(screen: pygame.Surface, player_pos: tuple) -> None:
    """Draw the player at the given (row, col) position."""
    pass  # Stub: to be implemented


def cell_to_pixel(row: int, col: int, cell_size: int = 32) -> tuple:
    """
    Convert grid (row, col) to pixel (x, y) for drawing.
    Returns (pixel_x, pixel_y).
    """
    pass  # Stub: to be implemented


def handle_window_close() -> None:
    """Clean up display resources when closing the window."""
    pass  # Stub: no-op unless cleanup needed later
