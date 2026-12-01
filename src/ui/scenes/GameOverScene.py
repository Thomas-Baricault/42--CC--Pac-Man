from typing import Any
from .Scene import Scene
from ..backgrounds.Fill import Fill
from ..components.Entry import Entry
from ..components.ScoreBoard import ScoreBoard
from ..components.TextButton import TextButton
from ..components.Title import Title
from ..widgets.Column import Column
from ..widgets.Row import Row
from ..widgets.Text import Text
from ...models.Config import Config
from ...models.Highscores import Highscores


class GameOverScene(Scene):
    """The game over screen"""

    def __init__(self, won: bool, score: int, *args: Any,
                 **kwargs: Any) -> None:
        self._entry = Entry(scale=3)
        self._score = score
        super().__init__(
            *args,
            **kwargs,
            children=[
                (Column(
                    background=Fill(color=(22, 22, 66)),
                    expand_x=True,
                    pad_y=48,
                    gap=36,
                    children=[
                        (Column(
                            gap=16,
                            children=[
                                (Title(text="GAME OVER"), "", 0),
                                (Text(
                                    text=("Congratulations! You beat the game!"
                                          if won else "You lose..."),
                                    color=(0, 127, 0) if won else (255, 0, 0)
                                ), "", 0)
                            ]
                        ), "", 0),
                        (ScoreBoard(), "n", 1),
                        (Column(
                            gap=8,
                            children=[
                                (Text(text=f"Your score: {score}"), "", 0),
                                (Row(
                                    gap=16,
                                    children=[
                                        (self._entry, "", 0),
                                        (TextButton(
                                            text="Ok",
                                            callback=self._validate
                                        ), "", 0)
                                    ]
                                ), "", 0)
                            ]
                        ), "", 0)
                    ]
                ), "n", 1)
            ]
        )
        self._entry.focused = True

    def _validate(self) -> None:
        from .HomeScene import HomeScene
        Highscores.get().insert(Highscores.Highscore(
            player_name=self._entry.text,
            score=self._score
        ))
        Highscores.to_file(Config.get().highscores_file_path)
        self.set_scene(HomeScene)
