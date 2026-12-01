from typing import Tuple
from .Ghost import Ghost
from .Maze import Maze


class Pinky(Ghost):
    """Pink ghost, Pinky, predicts Pac-Man's path

    It aims two tiles ahead, leading to sudden collisions if Pac-Man moves
    straight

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

        return 1

    @property
    def spawn(self) -> Tuple[int, int]:
        """The ghost spawn position

        Returns
        -------
        Tuple[int, int]
            The position
        """

        return (1, 0)

    @property
    def target(self) -> Tuple[int, int] | None:
        """The targeted position

        Returns
        -------
        Tuple[int, int] | None
            The position
        """

        pos = (self._target.x, self._target.y)
        delta = self._target.direction.delta
        for _ in range(4):
            if Maze.is_closed(*pos, self._target.direction):
                break
            pos = (pos[0] + delta[0], pos[1] + delta[1])
        return pos
