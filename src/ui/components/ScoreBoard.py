from copy import copy
from typing import Any, Iterable, List
from ..widgets.Column import Column
from ..widgets.Row import Row
from ..widgets.Text import Text
from ...animation import Animation, Keyframe
from ...models import Highscores


class ScoreBoard(Row):
    """Representation of the scoreboard"""

    def __init__(self, **kwargs: Any) -> None:
        def build_column(title: str, values: Iterable[Any]) -> Column:
            texts = []
            for i, value in enumerate(values):
                animation = copy(rotate_color)
                animation.set(i * animation.duration // 10)
                texts.append(Text(
                    text=str(value),
                    scale=1.6,
                    animation=animation
                ))
            return Column(
                gap=24,
                children=[
                    (Text(text=title,), "e", 0),
                    (Column(
                        gap=12,
                        children=[
                            (text, "e", 0)
                            for text in texts
                        ]
                    ), "e", 0)
                ]
            )

        def build_places(scores: Iterable[int]) -> List[str]:
            res = []
            place = 0
            last = None
            for i, score in enumerate(scores):
                if last and score != last:
                    place = i
                if place == 0:
                    res.append("1st")
                elif place == 1:
                    res.append("2nd")
                elif place == 2:
                    res.append("3rd")
                else:
                    res.append(f"{place + 1}th")
                last = score
            return res

        rotate_color = Animation(
            duration=2000,
            repeated=True,
            keyframes=[
                (0, Keyframe(color=(255, 0, 0))),
                (0.165, Keyframe(color=(255, 255, 0))),
                (0.33, Keyframe(color=(0, 255, 0))),
                (0.5, Keyframe(color=(0, 255, 255))),
                (0.665, Keyframe(color=(0, 0, 255))),
                (0.835, Keyframe(color=(255, 0, 255))),
                (1, Keyframe(color=(255, 0, 0))),
            ]
        )
        highscores = Highscores.get()
        super().__init__(
            **kwargs,
            gap=48,
            children=[
                (build_column(
                    "",
                    build_places(map(lambda s: s.score, highscores.highscores))
                ), "", 0),
                (build_column(
                    "NAME",
                    map(lambda s: s.player_name, highscores.highscores)
                ), "", 0),
                (build_column(
                    "SCORE",
                    map(lambda s: s.score, highscores.highscores)
                ), "", 0)
            ]
        )
