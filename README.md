# Sokoban

## Project Overview

A classic Sokoban puzzle game built with Python and pygame. The player pushes boxes onto goal squares. All state is passed explicitly between modules; there is no global mutable state.

## How to Run

1. Install dependencies: `pip install -r requirements.txt`
2. Run the game: `python main.py`

## Controls

- **Arrow keys** (or WASD): Move the player / push boxes
- **R** (or similar): Restart level (to be implemented)
- **Escape** or close window: Quit

## What's Done

- Project scaffold: `main.py`, `game.py`, `renderer.py`, `levels.py`
- Level data format and sample levels in `levels.py`
- Stub functions with docstrings for game logic and rendering
- Pygame window opens and runs a minimal loop

## What's Left

- Implement `create_initial_state` to parse level data into player_pos, box_positions, goal_positions
- Implement move validation and `apply_move` in `game.py`
- Implement win condition in `check_win`
- Implement all drawing functions in `renderer.py` (grid, goals, boxes, player)
- Wire keyboard input in `main.py` to `apply_move` and update state
- Optional: level selection, restart, undo


EVERYTHING ABOVE WAS FROM THE LAST PERSON:

THIS IS FROM ANSH

The initial rendering wasn't working so I had to edit that to make it so I could see anything in Pygames. 
Additionally I wasn't able to push the boxes so that didn't work and I had to fix that. I then added a
couple more levels so that there was more to the game and it was actually playable.
