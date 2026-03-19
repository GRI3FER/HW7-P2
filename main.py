"""
Entry point for the Sokoban game. Initializes pygame, loads a level,
and runs the main game loop. Delegates game logic to game.py and
drawing to renderer.py.
"""

import pygame

from game import create_initial_state, apply_move, check_win
from levels import get_level, LEVELS  # CHANGED: import LEVELS to know total levels
from renderer import init_display, draw_game, handle_window_close


def run_game() -> None:
    pygame.init()
    screen, clock = init_display()

    # CHANGED: track current level
    level_index = 0

    # CHANGED: load first level
    level_data = get_level(level_index)
    state = create_initial_state(level_data)

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            # movement (KEYDOWN so it doesn't spam)
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    state = apply_move(state, "up")
                elif event.key == pygame.K_DOWN:
                    state = apply_move(state, "down")
                elif event.key == pygame.K_LEFT:
                    state = apply_move(state, "left")
                elif event.key == pygame.K_RIGHT:
                    state = apply_move(state, "right")

        draw_game(screen, state)
        pygame.display.flip()
        clock.tick(60)

        # CHANGED: check win → go to next level
        if check_win(state):
            print(f"Level {level_index} complete!")

            level_index += 1  # move to next level

            # CHANGED: check if no more levels
            if level_index >= len(LEVELS):
                print("You beat all levels! 🎉")
                running = False
            else:
                # CHANGED: load next level
                level_data = get_level(level_index)
                state = create_initial_state(level_data)

    handle_window_close()
    pygame.quit()


if __name__ == "__main__":
    run_game()