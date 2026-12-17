# F26_IST242_Final_Project



A 2d top-down dungeon survival game built with Pygame. The player is placed inside of a room and must survive waves of enemies.

The goal of the game is to defeat enemies to increase your score before the player's health runs out. Gameplay increases in difficulty through enemies with different attributes and more enemies the higher the score.

# Gameplay Screenshot
![Gameplay Screenshot](image.png)

# Gameplay Video
<video controls src="Dungeon Survival Gameplay.mp4" title="Title"></video>

# Current Scope

## Implemented Features

Dungeon room with boundaries,
Player movement and animations,
Directional attacks,
Enemy Slime,
Enemy health and knockback,
Player health and damage,
Enemy respawning,
Score system for defeating enemies,
Saving and displaying the high score,
hit animation,
Multiple enemies spawning in the dungeon,
Different enemy variations.

## Work in Progress

Idle animation,
Power-up/Health awarded for defeating enemies,
Pillars as dungeon obstacles,
Graphical improvement to the dungeon environment.

# Controls

W = Move up

A = Move left

S = Move down

D = Move right

Left Mouse Buttom = Attack

# How to Run

## Requirements

Python 3.13
Pygame-ce

## Running Your Code

### Install libraries and dependencies

pip install -r requirements.txt

### Play the game

python main.py

### Run the test suite

pytest test_logic.py -v

# Assets and Credits

Dungeon Tileset II - 0x72
https://0x72.itch.io/dungeontileset-ii

Character Template - ErisEsra()
https://erisesra.itch.io/character-templates-pack


# References

Used for inspiration during the creation of the slime enemy.
https://youtu.be/P3R03JrfDjk?si=YZLfbt2isRDgSs5J
