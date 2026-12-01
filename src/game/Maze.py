from __future__ import annotations
from copy import copy
from enum import Enum
from mazegenerator.mazegenerator import MazeGenerator
from pygame import Surface
from typing import List, Tuple
from ..animation import Animation, Keyframe
from ..assets import SpriteSheet
from ..models import Config


class Maze:
    """Class to interact with the maze generator

    Attributes
    ----------
    CELL_SIZE : int
        The cell render size
    WALLS_BLINK : Animation
        The walls blink animation
    PACGUM_ANIM : Animation
        The pacgums animation
    width : int
        The width of the maze
    height : int
        The height of the maze
    animation : Animation
        The maze animation

    Class Methods
    -------------
    is_locked(x, y) -> bool
        Check if a maze cell is locked
    is_closed(x, y, direction) -> bool
        Check if a maze wall is closed
    is_open(x, y, direction) -> bool
        Check if a maze wall is open
    generate(level) -> None
        Generate the maze
    take_super_pacgum(pacman) -> bool
        Take a super pacgum if possible
    take_pacgum(pacman) -> bool
        Take a pacgum if possible
    check_win() -> bool
        Check if the level is won
    update(dt) -> None
        Update the maze
    render(surface) -> None
        Render the maze on a surface
    """

    class Direction(Enum):
        """Enum that represent cardinal directions

        Values
        ------
        NORTH : 0
            North direction
        EAST : 1
            East direction
        SOUTH : 2
            South direction
        WEST : 3
            West direction

        Attributes
        ----------
        opposite : Maze.Direction
            The opposite direction
        delta : Tuple[int, int]
            The coordinates delta

        Static Methods
        --------------
        diff(a, b) -> Maze.Direction
            Returns the direction difference between two positions
        move(pos, direction) -> Tuple[int, int]
            Move a position toward a direction
        """

        NORTH = 0
        EAST = 1
        SOUTH = 2
        WEST = 3

        @staticmethod
        def diff(a: Tuple[int, int], b: Tuple[int, int]) -> Maze.Direction:
            """Returns the direction difference between two positions

            Parameters
            ----------
            a : Tuple[int, int]
                The first direction
            b : Tuple[int, int]
                The second direction

            Returns
            -------
            Maze.Direction
                The difference
            """

            if a[0] == b[0]:
                if a[1] - 1 == b[1]:
                    return Maze.Direction.NORTH
                if a[1] + 1 == b[1]:
                    return Maze.Direction.SOUTH
            if a[1] == b[1]:
                if a[0] - 1 == b[0]:
                    return Maze.Direction.WEST
                if a[0] + 1 == b[0]:
                    return Maze.Direction.EAST
            raise Exception("positions must be neighbours")

        @staticmethod
        def move(pos: Tuple[int, int],
                 direction: Maze.Direction) -> Tuple[int, int]:
            """Move a position toward a direction

            Parameters
            ----------
            pos : Tuple[int, int]
                The position
            direction : Maze.Direction
                The direction

            Returns
            -------
            Tuple[int, int]
                The result direction
            """

            delta = direction.delta
            return (pos[0] + delta[0], pos[1] + delta[1])

        @property
        def opposite(self) -> Maze.Direction:
            """The opposite direction

            Returns
            -------
            Maze.Direction
                The direction
            """

            if self == Maze.Direction.NORTH:
                return Maze.Direction.SOUTH
            if self == Maze.Direction.EAST:
                return Maze.Direction.WEST
            if self == Maze.Direction.SOUTH:
                return Maze.Direction.NORTH
            return Maze.Direction.EAST

        @property
        def delta(self) -> Tuple[int, int]:
            """The coordinates delta

            Returns
            -------
            Tuple[int, int]
                The delta
            """

            if self == Maze.Direction.NORTH:
                return (0, -1)
            if self == Maze.Direction.EAST:
                return (1, 0)
            if self == Maze.Direction.SOUTH:
                return (0, 1)
            return (-1, 0)

    CELL_SIZE = 20

    WALLS_BLINK = Animation(
        duration=1500,
        keyframes=[
            (0, Keyframe(walls_blink=False)),
            (0.125, Keyframe(walls_blink=True)),
            (0.25, Keyframe(walls_blink=False)),
            (0.375, Keyframe(walls_blink=True)),
            (0.5, Keyframe(walls_blink=False)),
            (0.625, Keyframe(walls_blink=True)),
            (0.75, Keyframe(walls_blink=False))
        ]
    )
    PACGUM_ANIM = Animation(
        duration=250,
        repeated=True,
        keyframes=[
            (0, Keyframe(hide_pacgums=False)),
            (0.5, Keyframe(hide_pacgums=True))
        ]
    )

    width: int
    height: int
    animation = Animation()
    _grid: List[List[bool]]
    _super_pacgums: List[Tuple[int, int]]
    _pacgums: List[Tuple[int, int]]

    @classmethod
    def is_locked(cls, x: int, y: int) -> bool:
        """Check if a maze cell is locked

        Parameters
        ----------
        x : int
            The x coordinate of the cell
        y : int
            The y coordinate of the cell

        Returns
        -------
        bool
            True if the cell is locked, False otherwise
        """

        return cls._grid[y * 2 + 1][x * 2 + 1]

    @classmethod
    def is_closed(cls, x: int, y: int, direction: Direction) -> bool:
        """Check if a maze wall is closed

        Parameters
        ----------
        x : int
            The x coordinate of the cell
        y : int
            The y coordinate of the cell
        direction : Direction
            The direction of the wall

        Returns
        -------
        bool
            True if the wall is closed, False otherwise
        """

        dx = 0
        dy = 0
        if direction == Maze.Direction.NORTH:
            dy = -1
        elif direction == Maze.Direction.EAST:
            dx = 1
        elif direction == Maze.Direction.SOUTH:
            dy = 1
        elif direction == Maze.Direction.WEST:
            dx = -1
        return cls._grid[y * 2 + 1 + dy][x * 2 + 1 + dx]

    @classmethod
    def is_open(cls, x: int, y: int, direction: Direction) -> bool:
        """Check if a maze wall is open

        Parameters
        ----------
        x : int
            The x coordinate of the cell
        y : int
            The y coordinate of the cell
        direction : Direction
            The direction of the wall

        Returns
        -------
        bool
            True if the wall is open, False otherwise
        """

        return not cls.is_closed(x, y, direction)

    @classmethod
    def generate(cls, level: int) -> None:
        """Generate the maze

        Parameters
        ----------
        level : int
            The level to generate
        """

        config = Config.get()
        cls.width = config.levels[level].width
        cls.height = config.levels[level].height
        try:
            generator = MazeGenerator(
                size=(cls.width, cls.height),
                entry_cell=(0, 0),
                exit_cell=(1, 0),
                perfect=False,
                seed=config.seed if level == 0 else 0
            )
        except RecursionError:
            raise Exception("maze is too big to be generated")
        except Exception as e:
            raise Exception(f"maze generation failed: {e}")
        cls._grid = [
            [False for _ in range(cls.width * 2 + 1)]
            for _ in range(cls.height * 2 + 1)
        ]
        cls._super_pacgums = [
            (0, 0),
            (cls.width - 1, 0),
            (cls.width - 1, cls.height - 1),
            (0, cls.height - 1)
        ]
        cls._pacgums = []
        for y in range(cls.height):
            for x in range(cls.width):
                pos = (x, y)
                cell = generator.maze[y][x]
                is_locked = (cell == 15)
                cls._grid[y * 2 + 1][x * 2 + 1] = is_locked
                if not is_locked and pos not in cls._super_pacgums:
                    cls._pacgums.append(pos)
                if y == 0 and (cell & 1):
                    cls._grid[y * 2][x * 2 + 1] = True
                if x == 0 and (cell & 8):
                    cls._grid[y * 2 + 1][x * 2] = True
                if cell & 4:
                    cls._grid[y * 2 + 2][x * 2 + 1] = True
                if cell & 2:
                    cls._grid[y * 2 + 1][x * 2 + 2] = True
        cls.animation = copy(cls.PACGUM_ANIM)

    @classmethod
    def take_super_pacgum(cls, pacman: Tuple[int, int, int, int]) -> bool:
        """Take a super pacgum if possible

        Parameters
        ----------
        pacman : Tuple[int, int, int, int]
            The Pac-Man collision box

        Returns
        -------
        bool
            True if a super pacgum was taken, False otherwise
        """

        from .Character import Character
        for super_pacgum in list(cls._super_pacgums):
            if Character.contact(pacman, (
                super_pacgum[0] * cls.CELL_SIZE + 9,
                super_pacgum[1] * cls.CELL_SIZE + 9,
                8,
                8
            ), 2):
                cls._super_pacgums.remove(super_pacgum)
                return True
        return False

    @classmethod
    def take_pacgum(cls, pacman: Tuple[int, int, int, int]) -> bool:
        """Take a pacgum if possible

        Parameters
        ----------
        pacman : Tuple[int, int, int, int]
            The Pac-Man collision box

        Returns
        -------
        bool
            True if a pacgum was taken, False otherwise
        """

        from .Character import Character
        for pacgum in list(cls._pacgums):
            if Character.contact(pacman, (
                pacgum[0] * cls.CELL_SIZE + 12,
                pacgum[1] * cls.CELL_SIZE + 12,
                2,
                2
            ), 2):
                cls._pacgums.remove(pacgum)
                return True
        return False

    @classmethod
    def check_win(cls) -> bool:
        """Check if the level is won

        Returns
        -------
        bool
            True if the level is won, False otherwise
        """

        if len(cls._super_pacgums) == 0 and len(cls._pacgums) == 0:
            cls.animation = cls.WALLS_BLINK
            cls.animation.restart()
            return True
        return False

    @classmethod
    def update(cls, dt: int) -> None:
        """Update the maze

        Parameters
        ----------
        dt : float
            The delta time in milliseconds
        """

        cls.animation.increment(dt)

    @classmethod
    def render(cls, surface: Surface) -> None:
        """Render the maze on a surface

        Parameters
        ----------
        surface : Surface
            The surface to draw on
        """

        for y in range(cls.height):
            for x in range(cls.width):
                cls._render_fill(surface, x, y)
                if x == 0:
                    cls._render_wall(surface, x, y, True)
                    cls._render_corner(surface, x, y + 1)
                    if y == 0:
                        cls._render_corner(surface, x, y)
                if y == 0:
                    cls._render_wall(surface, x, y, False)
                    cls._render_corner(surface, x + 1, y)
                cls._render_wall(surface, x + 1, y, True)
                cls._render_wall(surface, x, y + 1, False)
                cls._render_corner(surface, x + 1, y + 1)
        if not cls.animation.current.get("hide_pacgums", False):
            for super_pacgum in cls._super_pacgums:
                SpriteSheet.get("environment").render(surface, (
                    super_pacgum[0] * cls.CELL_SIZE + 4,
                    super_pacgum[1] * cls.CELL_SIZE + 4
                ), 1, 1)
        for pacgum in cls._pacgums:
            SpriteSheet.get("environment").render(surface, (
                pacgum[0] * cls.CELL_SIZE + 4,
                pacgum[1] * cls.CELL_SIZE + 4
            ), 1, 0)

    @classmethod
    def _render_fill(cls, surface: Surface, x: int, y: int) -> None:
        if cls._grid[y * 2 + 1][x * 2 + 1]:
            SpriteSheet.get("environment").render(surface, (
                x * cls.CELL_SIZE + 4,
                y * cls.CELL_SIZE + 4
            ), 1, 36 + cls.animation.current.get("walls_blink", 0))

    @classmethod
    def _render_wall(cls, surface: Surface, x: int, y: int,
                     vertical: bool) -> None:
        if vertical and cls._grid[y * 2 + 1][x * 2]:
            SpriteSheet.get("environment").render(surface, (
                x * cls.CELL_SIZE - 6,
                y * cls.CELL_SIZE + 4
            ), 1, 2 + cls.animation.current.get("walls_blink", 0))
        elif not vertical and cls._grid[y * 2][x * 2 + 1]:
            SpriteSheet.get("environment").render(surface, (
                x * cls.CELL_SIZE + 4,
                y * cls.CELL_SIZE - 6
            ), 1, 4 + cls.animation.current.get("walls_blink", 0))

    @classmethod
    def _render_corner(cls, surface: Surface, x: int, y: int) -> None:
        n = 0
        if y * 2 > 0 and cls._grid[y * 2 - 1][x * 2]:
            n += 1
        if x * 2 < len(cls._grid[0]) - 1 and cls._grid[y * 2][x * 2 + 1]:
            n += 2
        if y * 2 < len(cls._grid) - 1 and cls._grid[y * 2 + 1][x * 2]:
            n += 4
        if x * 2 > 0 and cls._grid[y * 2][x * 2 - 1]:
            n += 8
        if n:
            SpriteSheet.get("environment").render(surface, (
                x * cls.CELL_SIZE - 6,
                y * cls.CELL_SIZE - 6
            ), 1, 4 + n * 2 + cls.animation.current.get("walls_blink", 0))
