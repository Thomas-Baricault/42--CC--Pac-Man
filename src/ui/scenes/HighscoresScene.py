from typing import Any
from .Scene import Scene
from ..backgrounds.Fill import Fill
from ..components.ScoreBoard import ScoreBoard
from ..components.TextButton import TextButton
from ..components.Title import Title
from ..widgets.Column import Column


class HighscoresScene(Scene):
    """The highscores scene"""

    def __init__(self, *args: Any, **kwargs: Any):
        from ..scenes import HomeScene
        super().__init__(
            *args,
            **kwargs,
            background=Fill(color=(22, 22, 66)),
            children=[
                (Column(
                    pad_y=48,
                    gap=36,
                    children=[
                        (Title(text="HIGHSCORES"), "", 0),
                        (Column(
                            expand_x=True,
                            gap=32,
                            children=[
                                (TextButton(
                                    text="Back",
                                    callback=lambda: self._set_scene(HomeScene)
                                ), "w", 0),
                                (ScoreBoard(), "n", 1)
                            ]
                        ), "", 0)
                    ]
                ), "n", 1)
            ]
        )
