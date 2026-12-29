# Prism Catcher

A fast 2D arcade game built with Python and Pygame. Colored orbs fall from the sky, and you catch only the ones that match your paddle. Switch colors in time, dodge the bombs, and keep up as the game gets faster.

![Gameplay](screenshots/gameplay.png)

## Features

- Paddle that switches between red, green and blue
- Bombs that end the game if you catch one
- Falling speed that increases with your score
- Three lives, shown as hearts
- Menu, pause and game over screens
- Score report with high score, orbs caught, orbs missed, wrong catches and accuracy
- Sound effects generated in code, so no audio files are needed

## How to run

You need Python 3 and Pygame 2.

```bash
pip install pygame
python Advanced_Prism_Catcher.py
```

## Controls

| Key | Action |
| --- | --- |
| Left / Right arrows | Move the paddle |
| Space | Change the paddle color |
| P | Pause or continue |
| Enter or Space | Start from the menu |
| R or Enter | Play again after game over |
| M or Esc | Return to the menu after game over |

## Rules

| What happens | Result |
| --- | --- |
| Catch an orb that matches your color | +10 points |
| Catch an orb of another color | Lose 1 life |
| Miss an orb | No life lost, but your accuracy drops |
| Catch a bomb | Game over |
| Lose all 3 lives | Game over |

The orbs speed up every 50 points, up to a maximum speed. The high score is kept until you close the game.

## Screenshots

| Menu | Game over |
| --- | --- |
| ![Menu](screenshots/menu.png) | ![Game over](screenshots/game_over.png) |

## How it works

The game runs at 60 frames per second. Each frame does three things:

1. `handle_events()` reads key presses and changes the game state (menu, playing, paused, game over).
2. `update()` moves the paddle and orbs, adds new orbs and checks collisions.
3. `draw()` draws the background, orbs, paddle and score.

Collisions use Pygame rectangles: the game checks whether the paddle's rectangle overlaps an orb's rectangle, then compares their colors.

## Team

This was a university team project by three students.

| Member | Work |
| --- | --- |
| Nour Alaa | Paddle movement, keyboard input, color switching, orb and bomb spawning, collision detection |
| Mohamed | Background, paddle and orb drawing, orb movement, visual effects code |
| Ahmed | Text and score display, scoring and speed, menu, pause and game over screens |
