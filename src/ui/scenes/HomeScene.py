from copy import copy
from typing import Any
from .GameScene import GameScene
from .HighscoresScene import HighscoresScene
from .InstructionsScene import InstructionsScene
from .Scene import Scene
from ..backgrounds.Fill import Fill
from ..components.TextButton import TextButton
from ..widgets.Column import Column
from ..widgets.Image import Image
from ...animation.Animation import Animation
from ...animation.Keyframe import Keyframe
from ...animation.utils import bounce, invert


class HomeScene(Scene):
    """The home scene"""

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        self._bounce_from_top = Animation(
            duration=1000,
            paused=True,
            timing_fn=bounce,
            keyframes=[
                (1, Keyframe(
                    y=-200,
                    offset_y=-48
                ))
            ]
        )
        come_from_top = Animation(
            duration=2000,
            timing_fn=invert,
            keyframes=[
                (1, Keyframe(
                    y=-300,
                    offset_y=-24
                ))
            ],
            callback=self._start_ft_anim
        )
        come_from_bottom = Animation(
            duration=2000,
            timing_fn=invert,
            keyframes=[
                (1, Keyframe(
                    y=300,
                    offset_y=24
                ))
            ]
        )
        super().__init__(
            *args,
            **kwargs,
            background=Fill(color=(22, 22, 66)),
            gap=72,
            children=[
                (Column(
                    gap=24,
                    children=[
                        (Image(
                            name="42",
                            animation=self._bounce_from_top
                        ), "", 0),
                        (Image(
                            name="logo",
                            animation=come_from_top
                        ), "", 0)
                    ]
                ), "s", 1),
                (Column(
                    gap=16,
                    children=[
                        (TextButton(
                            text="Start Game",
                            scale=3,
                            animation=copy(come_from_bottom),
                            callback=lambda: self.set_scene(GameScene)
                        ), "", 0),
                        (TextButton(
                            text="View Highscores",
                            scale=3,
                            animation=copy(come_from_bottom),
                            callback=lambda: self.set_scene(HighscoresScene)
                        ), "", 0),
                        (TextButton(
                            text="Instructions",
                            scale=3,
                            animation=copy(come_from_bottom),
                            callback=lambda: self.set_scene(InstructionsScene)
                        ), "", 0),
                        (TextButton(
                            text="Exit",
                            scale=3,
                            animation=copy(come_from_bottom),
                            callback=lambda: self.close_window()
                        ), "", 0)
                    ]
                ), "n", 1)
            ]
        )

    def _start_ft_anim(self) -> None:
        self._bounce_from_top.paused = False
