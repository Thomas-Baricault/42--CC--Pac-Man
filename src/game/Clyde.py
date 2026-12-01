from typing import Tuple
from .Ghost import Ghost
from .Maze import Maze


class Clyde(Ghost):
    """Clyde, the orange ghost, changes between chasing and retreating

    When close, it goes into random mode

    Attributes
    ----------
    id : int
        The ghost id
    spawn : Tuple[int, int]
        The ghost spawn position
    target : Tuple[int, int] | None
        The targeted position
    """

    @property
    def id(self) -> int:
        """The ghost id

        Returns
        -------
        int
            The id
        """

        return 3

    @property
    def spawn(self) -> Tuple[int, int]:
        """The ghost spawn position

        Returns
        -------
        Tuple[int, int]
            The position
        """

        return (0, Maze.height - 2)

    @property
    def target(self) -> Tuple[int, int] | None:
        """The targeted position

        Returns
        -------
        Tuple[int, int] | None
            The position
        """

        if abs(self.x - self._target.x) + abs(self.y - self._target.y) < 8:
            return None
        return (self._target.x, self._target.y)
