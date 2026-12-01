from typing import Tuple
from .Ghost import Ghost
from .Maze import Maze


class Blinky(Ghost):
    """Blinky, the red ghost, chases Pac-Man directly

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

        return 0

    @property
    def spawn(self) -> Tuple[int, int]:
        """The ghost spawn position

        Returns
        -------
        Tuple[int, int]
            The position
        """

        return (Maze.width - 1, 1)

    @property
    def target(self) -> Tuple[int, int] | None:
        """The targeted position

        Returns
        -------
        Tuple[int, int] | None
            The position
        """

        return (self._target.x, self._target.y)
