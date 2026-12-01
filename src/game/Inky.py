from random import randint
from typing import Tuple
from .Character import Character
from .Ghost import Ghost
from .Maze import Maze


class Inky(Ghost):
    """Inky, the cyan ghost, aims random cells

    Attributes
    ----------
    id : int
        The ghost id
    spawn : Tuple[int, int]
        The ghost spawn position
    target : Tuple[int, int] | None
        The targeted position
    """

    def __init__(self, target: Character) -> None:
        self._target_pos: Tuple[int, int] | None = None
        super().__init__(target)

    @property
    def id(self) -> int:
        """The ghost id

        Returns
        -------
        int
            The id
        """

        return 2

    @property
    def spawn(self) -> Tuple[int, int]:
        """The ghost spawn position

        Returns
        -------
        Tuple[int, int]
            The position
        """

        return (Maze.width - 2, Maze.height - 1)

    @property
    def target(self) -> Tuple[int, int] | None:
        """The targeted position

        Returns
        -------
        Tuple[int, int] | None
            The position
        """

        if self._target_pos is None or (self.x, self.y) == self._target_pos:
            while True:
                self._target_pos = (
                    randint(0, Maze.width - 1),
                    randint(0, Maze.height - 1)
                )
                if not Maze.is_locked(*self._target_pos):
                    break
        return self._target_pos
