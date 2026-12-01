*This project has been created as part of the 42 curriculum by jogamber, tbaricau*

# Pac-Man

## Description

The goal of this project was to create a complete and playable Pac-Man game like.

## Features

- Fully playable game
- Custom GUI render
- Cheat mode
- Scoreboard

## Instructions

Create the virtual environment
```Shell
make venv
```

Install all the dependencies
```Shell
make install
```

Run using the default map file
```Shell
make run
```

Run using a custom config file
```Shell
python3 pac-man.py <your_config_file>.json [--cheat]
```

Run in debug mode
```Shell
make debug
```

Run in with cheat mode on
```Shell
make cheat
```

Clean directory files
```Shell
make clean
```

Check the norm and the typing
```Shell
make lint
make lint-strict
```

Build the project
```Shell
make build
```

## Configuration

A config file has to be in JSON format.

Lines starting by ``#`` are comments and are ignored.

The valid keys are:
- ``highscores_file_path``: the file path used to save the highscores, default is 'highscores.json'
- ``lives``: the number of lives Pac-Man has (at least 1), default is 3
- ``time_limit``: the time limit to complete a level in seconds (at least 1), default is 90
- ``points_per_pacgum``: the number of points earned for eating a pacgum, default is 10
- ``points_per_super_pacgum``: the number of points earned for eating a super pacgum, default is 50
- ``points_per_ghost``: the number of points earned for eating a ghost, default is 200
- ``seed``: the seed used to generate the first level, default 42
- ``levels``: the levels, each level is in format ``{width: <n>, height: <n>}``, width and height has to be greater or equal to 3

Example of valid config file:
```JSON
{
    "lives": 3,
    "time_limit": 90,
    "points_per_pacgum": 10,
    "points_per_super_pacgum": 50,
    "points_per_ghost": 200,
    "seed": 42,
    "levels": [
        {
            "width": 10,
            "height": 10
        },
        {
            "width": 10,
            "height": 10
        },
        {
            "width": 10,
            "height": 10
        },
        {
            "width": 10,
            "height": 10
        },
        {
            "width": 10,
            "height": 10
        },
        {
            "width": 10,
            "height": 10
        },
        {
            "width": 10,
            "height": 10
        },
        {
            "width": 10,
            "height": 10
        },
        {
            "width": 10,
            "height": 10
        },
        {
            "width": 10,
            "height": 10
        }
    ]
}
```

## Highscore

Highscores are stored in a JSON file.

Only the 10 best scores are kept.

At the end of each game, the player can enter their name to save their best score, and if it is among the top 10, it is added and the best scores are then they are wrote to the highscores file.

Highscores are implemented in a singleton model class, so data are accessible from everywhere in code.

Example of an highscore file:
```JSON
{
    "highscores": [
        {
            "player_name": "Player 0",
            "score": 1000000
        },
        {
            "player_name": "Player 1",
            "score": 73
        },
        {
            "player_name": "Player 2",
            "score": 42
        }
    ]
}
```

## Maze Generation

The maze generator that we received has multiple problems. No documentation, no example. We managed to get it working anyway but it has 2 more problems. First of all there is no error handling for some cases, so we had to put the call to the generator into a 'try/except'. The second problem is that from a certain size, the maze generator seams to run forever. After some testing, it appears that the pathfinding method used by the maze generator is not very optimized. Thanks to multithreading, we were able to interrupt the generation of the maze and raise an error after 3 seconds if no result was found.

## Implementation

All this project is written in object oriented programming.

Each widget of the UI is a class at is own. Widget system is made by composing multiple base classes. Those base classes add specific features, for example ``Focusable`` add the ability for the widget to be focused, and ``Button`` add the behaviour of a button.

For animation, this work as follow. An animation has keyframes. Each keyframe has a number between 0 and 1 associated to it. To compute the keyframe at a time, we calculate the actual animation timing (between 0 and 1), we take the two keyframes surrounding this timing and interpolate them. Using timing functions, we can ajust the animation timing to create things like smooth animations.

At each frame, pygame give the amount of time elapsed since the last frame, so we update game entities and animations by this amount of time so the display remains smooth and at the same pace.

## General Software Architecture

Code is split in multiple parts.

First of all is the UI. There is a class that represent the game window, this window render a scene. Scene classes represent the game parts, for example the home screen, the game screen, the game over screen. In each scene there are widgets. Widget are use to display informations or allow user interaction. This is a fully modular system because thanks to the layout widgets, they can be placed automatically and reactively.

Each character of the game is based on a same class which has the basics to evoluate in the maze. And then a specific class is derivate from this base class for all specific character (Pac-Man and the four ghosts).

The link between the game and the user interface is provided by the game scene, which is a basic scene and runs the game simultaneously.

## Project Management

Roles:
- jogamber
    - Maze implementation
    - Debuging
- tbaricau
    - UI
    - Game engine

Beccause the project wasn't too complex, we just use messages to organize us.

## Resources

Pygame documentation:

<https://www.pygame.org/docs/>

continuous_threading documentation:

<https://pypi.org/project/continuous-threading/>

Pac-Man ghost behaviours:

<https://pacman.fandom.com/wiki/Maze_Ghost_AI_Behaviors>

Pac-Man spritesheet:

<https://www.spriters-resource.com/arcade/pacman/asset/52631/>

AI was used in its minimal form, just to get some code examples of pyinstaller usage, or pygame specific cases.
