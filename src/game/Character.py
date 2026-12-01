from __future__ import annotations
from abc import ABC, abstractmethod
from copy import deepcopy
from pygame import Surface
from random import choice
from typing import Tuple
from .Maze import Maze
from ..animation import Animation
from ..assets import SpriteSheet


class Character(ABC):
    """Base class for characters

    Attributes
    ----------
    spawn : Tuple[int, int]
        The character spawn position
    x : int
        The character x coordinate
    y : int
        The character y coordinate
    direction : Maze.Direction
        The character direction
    pos : Tuple[int, int]
        The character render position
    box : Tuple[int, int, int, int]
        The character box
    animation : Animation
        The character animation
    hide : bool
        If the character is hidden
    speed : float
        The character speed

    Methods
    -------
    get_frame() -> int
        Returns the actual animation frame
    choose_random_direction() -> Maze.Direction
        Choose a random direction between those possibles
    choose_direction() -> Maze.Direction
        Choose a direction to follow
    turn_back() -> None
        Turn back
    update(dt) -> None
        Update the character
    render(surface) -> None
        Render the character on a surface

    Static Methods
    --------------
    contact(a, b, t = 0) -> bool
        Check if two characters are in contact
    """

    @staticmethod
    def contact(a: Character | Tuple[int, int, int, int],
                b: Character | Tuple[int, int, int, int],
                t: int = 0) -> bool:
        """Check if two characters are in contact

        Parameters
        ----------
        a : Character | Tuple[int, int, int, int]
            The first character or collision box
        b : Character | Tuple[int, int, int, int]
            The second character or collision box
        t : int
            The superposition tolerance

        Returns
        -------
        bool
            True if there are in contact, False otherwise
        """

        if isinstance(a, Character):
            ba = a.box
        else:
            ba = a
        if isinstance(b, Character):
            bb = b.box
        else:
            bb = b
        ba = (ba[0] + t, ba[1] + t, ba[2] - t * 2, ba[3] - t * 2)
        bb = (bb[0] + t, bb[1] + t, bb[2] - t * 2, bb[3] - t * 2)
        return not (
            ba[0] >= bb[0] + bb[2] or
            ba[1] >= bb[1] + bb[3] or
            bb[0] >= ba[0] + ba[2] or
            bb[1] >= ba[1] + ba[3]
        )

    def __init__(self) -> None:
        self._x, self._y = self.spawn
        self._d: float = 0
        self.direction = Maze.Direction.EAST
        self.hide = False

    @property
    def spawn(self) -> Tuple[int, int]:
        """The character spawn position

        Returns
        -------
        Tuple[int, int]
            The position
        """

        return (0, 0)

    @property
    def x(self) -> int:
        """The character x coordinate

        Returns
        -------
        int
            The x coordinate
        """

        return self._x

    @property
    def y(self) -> int:
        """The character y coordinate

        Returns
        -------
        int
            The y coordinate
        """

        return self._y

    @property
    def direction(self) -> Maze.Direction:
        """The character direction

        Returns
        -------
        Maze.Direction
            The direction
        """

        return self._direction

    @direction.setter
    def direction(self, value: Maze.Direction) -> None:
        """Set the character direction

        Parameters
        ----------
        value : Maze.Direction
            The new direction
        """

        self._direction = value

    @property
    def pos(self) -> Tuple[int, int]:
        """The character render position

        Returns
        -------
        Tuple[int, int]
            The position
        """

        x = 4 + self._x * Maze.CELL_SIZE
        y = 4 + self._y * Maze.CELL_SIZE
        d = self.direction.delta
        return (
            x + int(self._d * Maze.CELL_SIZE * d[0]),
            y + int(self._d * Maze.CELL_SIZE * d[1])
        )

    @property
    def box(self) -> Tuple[int, int, int, int]:
        """The character box

        Returns
        -------
        Tuple[int, int, int, int]
            The box
        """

        return (
            *self.pos,
            Maze.CELL_SIZE,
            Maze.CELL_SIZE
        )

    @property
    def animation(self) -> Animation:
        """The character animation

        Returns
        -------
        Animation
            The animation
        """

        return self._animation

    @animation.setter
    def animation(self, value: Animation) -> None:
        """Set the character animation

        Parameters
        ----------
        value : Animation
            The new animation
        """

        self._animation = deepcopy(value)

    @property
    def hide(self) -> bool:
        """If the character is hidden

        Returns
        -------
        bool
            True if the character is hidden, False otherwise
        """

        return self._hide

    @hide.setter
    def hide(self, value: bool) -> None:
        """Set if the character is hidden

        Parameters
        ----------
        value : bool
            True if the character is hidden, False otherwise
        """

        self._hide = value

    @property
    def speed(self) -> float:
        """The character speed

        Returns
        -------
        float
            The speed
        """

        return 1

    @abstractmethod
    def get_frame(self) -> int:
        """Returns the actual animation frame

        Returns
        -------
        int
            The frame id
        """

        return int(self.animation.current.get("frame", 0))

    def choose_random_direction(self) -> Maze.Direction:
        """Choose a random direction between those possibles

        Returns
        -------
        Maze.Direction
            The direction
        """

        availables = [d
                      for d in Maze.Direction
                      if Maze.is_open(self.x, self.y, d)]
        strict = list(filter(
            lambda d: d != self.direction.opposite,
            availables
        ))
        return choice(strict) if strict else choice(availables)

    @abstractmethod
    def choose_direction(self) -> Maze.Direction:
        """Choose a direction to follow

        Returns
        -------
        Maze.Direction
            The direction
        """

        ...

    def turn_back(self) -> None:
        """Turn back"""

        self.direction = self.direction.opposite
        if self._d != 0:
            self._d = 1 - self._d
            d = self.direction.delta
            self._x -= d[0]
            self._y -= d[1]

    def update(self, dt: int) -> None:
        """Update the character

        Parameters
        ----------
        dt : int
            Delta time in milliseconds
        """

        if self._d == 0:
            self.direction = self.choose_direction()
        if Maze.is_open(self.x, self.y, self.direction):
            self._d += self.speed / 1000 * dt
            if self._d >= 1:
                self._d = 0
                d = self.direction.delta
                self._x += d[0]
                self._y += d[1]
        self.animation.increment(dt)

    def render(self, surface: Surface) -> None:
        """Render the character on a surface

        Parameters
        ----------
        surface : Surface
            The surface to draw on
        """

        if self.hide is False:
            SpriteSheet.get("characters").render(
                surface,
                self.pos,
                1,
                self.get_frame()
            )
