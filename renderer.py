"""
Pygame display layer for Sokoban. Handles window setup, drawing the grid,
player, boxes, and goals. No game logic; only rendering based on state.
"""

import pygame

SCREEN_WIDTH = 640
SCREEN_HEIGHT = 480
CELL_SIZE = 32  # CHANGED: define cell size


def init_display() -> tuple:
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    return screen, clock


# CHANGED: draw walls and floor
def draw_grid(screen: pygame.Surface, grid: list) -> None:
    for r, row in enumerate(grid):
        for c, cell in enumerate(row):
            x, y = cell_to_pixel(r, c)
            if cell == "#":
                pygame.draw.rect(screen, (100, 100, 100), (x, y, CELL_SIZE, CELL_SIZE))  # gray wall
            else:
                pygame.draw.rect(screen, (50, 50, 50), (x, y, CELL_SIZE, CELL_SIZE))  # dark floor


def cell_to_pixel(row: int, col: int, cell_size: int = CELL_SIZE) -> tuple:
    return col * cell_size, row * cell_size  # CHANGED


def draw_player(screen: pygame.Surface, player_pos: tuple) -> None:
    x, y = cell_to_pixel(*player_pos)
    pygame.draw.rect(screen, (255, 0, 0), (x, y, CELL_SIZE, CELL_SIZE))  # red player


def draw_boxes(screen: pygame.Surface, box_positions: list) -> None:
    for r, c in box_positions:
        x, y = cell_to_pixel(r, c)
        pygame.draw.rect(screen, (139, 69, 19), (x, y, CELL_SIZE, CELL_SIZE))  # brown box


def draw_goals(screen: pygame.Surface, goal_positions: list) -> None:
    for r, c in goal_positions:
        x, y = cell_to_pixel(r, c)
        pygame.draw.rect(screen, (0, 255, 0), (x, y, CELL_SIZE, CELL_SIZE))  # green goal


def draw_game(screen: pygame.Surface, state: dict) -> None:
    # CHANGED: draw walls/floor first
    draw_grid(screen, state["grid"])
    draw_goals(screen, state["goal_positions"])
    draw_boxes(screen, state["box_positions"])
    draw_player(screen, state["player_pos"])


def handle_window_close() -> None:
    pass