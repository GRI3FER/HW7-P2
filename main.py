"""
Entry point for the Sokoban game. Initializes pygame, loads a level,
and runs the main game loop. Delegates game logic to game.py and
drawing to renderer.py.
"""

import pygame

from game import create_initial_state, apply_move, check_win
from levels import get_level
from renderer import init_display, draw_game, handle_window_close


def run_game() -> None:
    """
    Run the main game loop: process input, update state, and redraw.
    Exits when the window is closed or the player quits.
    """
    pygame.init()
    screen, clock = init_display()

    # Load first level and create initial game state (no global state)
    level_data = get_level(0)
    state = create_initial_state(level_data)

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                # Will call apply_move(state, direction) and update state
                pass  # Stub: key handling to be implemented

        # Stub: redraw current state
        draw_game(screen, state)
        pygame.display.flip()
        clock.tick(60)

    handle_window_close()
    pygame.quit()


if __name__ == "__main__":
    run_game()
