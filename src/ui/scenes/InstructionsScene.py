from typing import Any
from .Scene import Scene
from ..backgrounds.Fill import Fill
from ..components.TextButton import TextButton
from ..components.Title import Title
from ..widgets.Column import Column
from ..widgets.Text import Text


class InstructionsScene(Scene):
    """The instructions scene"""

    def __init__(self, *args: Any, **kwargs: Any):
        from ..scenes import HomeScene
        paragraph = [
            (Column(
                expand_x=True,
                gap=8,
                children=[
                    (Text(
                        scale=1.8,
                        text=part
                    ), "w", 0)
                    for part in line
                ]
            ), "", 0)
            for line in [
                ["You can move Pac-Man using the arrow keys"],
                ["You can change Pac-Man's looking direction using",
                 "the arrow keys."],
                ["To win a level you must eat all the pacgums."],
                ["If you run out of time, you lose a life"],
                ["If a ghost catches you, you lose a life."],
                ["You lose the game if you run out of lives."],
                ["If you eat a super pacgum, ghosts become edible",
                 "for a short time."],
                ["You win the game if you beat all the levels."]
            ]
        ]
        super().__init__(
            *args,
            **kwargs,
            background=Fill(color=(22, 22, 66)),
            children=[
                (Column(
                    pad_y=48,
                    gap=36,
                    children=[
                        (Title(text="INSTRUCTIONS"), "", 0),
                        (Column(
                            expand_x=True,
                            gap=32,
                            children=[
                                (TextButton(
                                    text="Back",
                                    callback=lambda: self._set_scene(HomeScene)
                                ), "w", 0),
                                (Column(
                                    gap=24,
                                    children=paragraph
                                ), "", 0)
                            ]
                        ), "", 0)
                    ]
                ), "n", 1)
            ]
        )
