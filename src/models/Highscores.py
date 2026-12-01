from __future__ import annotations
from pydantic import BaseModel, Field, StrictInt
from typing import Any, ClassVar, List
from .Model import Model


class Highscores(Model):
    """Representation of the highscores

    Attributes
    ----------
    highscores : List[Highscore]
        The highscores

    Methods
    -------
    insert(highscore) -> None
        Insert a new highscore
    """

    class Highscore(BaseModel):
        """A single highscore entry

        Attributes
        ----------
        player_name : str
            The name of the player who made the highscore
        score : int
            The score
        """

        player_name: str = Field(max_length=10)
        score: StrictInt = Field(ge=0)

    _instance: ClassVar[Highscores | None] = None

    highscores: List[Highscore] = Field(default=[], max_length=10)

    @classmethod
    def from_file(cls, path: str) -> None:
        """Load the highscores from a file

        Parameters
        ----------
        path : str
            The path of the file
        """

        try:
            super().from_file(path)
        except FileNotFoundError:
            cls._instance = Highscores()

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)
        self.highscores.sort(key=lambda x: x.score, reverse=True)

    def insert(self, highscore: Highscore) -> None:
        """Insert a new highscore

        Parameters
        ----------
        highscore : Highscore
            The highscore to insert
        """

        self.highscores = sorted(
            self.highscores + [highscore],
            key=lambda x: x.score,
            reverse=True
        )[:10]
