# Pac-Man

## Instructions

To run the game, just run the following command
```Shell
./pac-man <your_config_file>.json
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

## Controls

You can use the arrow keys to move Pac Man.

During the game, press escape to pause the game.

To navigate in the UI you can use the mouse, or use tab key to navigate through menu buttons, shift + tab to navigate in reverse mode, and enter to validate.
