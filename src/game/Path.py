from typing import Tuple
from .Maze import Maze


class Path:
    """Representation of a path

    Attributes
    ----------
    ended : bool
        If the path is ended
    length : int
        The length of the path

    Methods
    -------
    next() -> Maze.Direction
        Returns the next direction to follow
    ajust(target) -> None
        Ajust the path to aim an another target position
    """

    def __init__(self, start: Tuple[int, int],
                 target: Tuple[int, int]) -> None:
        """
        Parameters
        ----------
        start : Tuple[int, int]
            The start position
        target : Tuple[int, int]
            The target position
        """

        self._pos = [start]
        self.ajust(target)

    @property
    def ended(self) -> bool:
        """If the path is ended

        Returns
        -------
        bool
            True if the path is ended, False otherwise
        """

        return len(self._pos) < 2

    @property
    def length(self) -> int:
        """The length of the path

        Returns
        -------
        int
            The length
        """

        return len(self._pos) - 1

    def next(self) -> Maze.Direction:
        """Returns the next direction to follow

        Returns
        -------
        Maze.Direction
            The direction
        """

        pos = self._pos.pop(0)
        return Maze.Direction.diff(pos, self._pos[0])

    def ajust(self, target: Tuple[int, int]) -> None:
        """Ajust the path to aim an another target position

        Parameters
        ----------
        target : Tuple[int, int]
            The new target position
        """

        grid = [[-1
                 for _ in range(Maze.width)]
                for _ in range(Maze.height)]
        for pos in self._pos:
            grid[pos[1]][pos[0]] = -2
        stack = [target]
        grid[target[1]][target[0]] = 0
        while stack:
            pos = stack.pop(0)
            for direction in Maze.Direction:
                if Maze.is_open(*pos, direction):
                    new_pos = Maze.Direction.move(pos, direction)
                    if grid[new_pos[1]][new_pos[0]] == -2:
                        grid[new_pos[1]][new_pos[0]] = grid[pos[1]][pos[0]] + 1
                        self._pos = self._pos[:self._pos.index(new_pos) + 1]
                        while new_pos != target:
                            pos = new_pos
                            for direction in Maze.Direction:
                                if Maze.is_open(*pos, direction):
                                    new_pos = Maze.Direction.move(pos,
                                                                  direction)
                                    if grid[new_pos[1]][new_pos[0]] == grid[
                                            pos[1]][pos[0]] - 1:
                                        self._pos.append(new_pos)
                                        break
                        return
                    elif grid[new_pos[1]][new_pos[0]] == -1:
                        grid[new_pos[1]][new_pos[0]] = grid[pos[1]][pos[0]] + 1
                        stack.append(new_pos)
