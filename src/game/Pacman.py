from enum import Enum
from typing import Callable, cast, Tuple
from .Character import Character
from .Maze import Maze
from ..animation import Animation, Keyframe
from ..animation.utils import stairs


class Pacman(Character):
    """Representation of Pac-Man

    Attributes
    ----------
    MOVE_ANIM : Animation
        The move animation
    DIE_ANIM : Animation
        The diying animation
    spawn : Tuple[int, int]
        The Pac-Man spawn position
    state : State
        The Pac-Man state
    looking : Maze.Direction
        The Pac-Man looking direction
    direction : Maze.Direction
        The Pac-Man direction
    speed : float
        The Pac-Man speed

    Methods
    -------
    get_frame() -> int
        Returns the actual animation frame
    choose_direction() -> Maze.Direction
        Choose a direction to follow
    update(dt) -> None
        Update Pac-Man
    """

    MOVE_ANIM = Animation(
        duration=250,
        repeated=True,
        timing_fn=stairs(4),
        keyframes=[
            (0, Keyframe(frame=8)),
            (0.25, Keyframe(frame=0)),
            (0.5, Keyframe(frame=1)),
            (0.75, Keyframe(frame=0))
        ]
    )

    DIE_ANIM = Animation(
        duration=2000,
        keyframes=[
            (0, Keyframe(frame=0)),
            (0.75, Keyframe(frame=11))
        ]
    )

    class State(Enum):
        """Enum that represent Pac-Man states

        Values
        ------
        NORMAL : 0
            The normal state
        DYING : 1
            The dying state
        """

        NORMAL = 0
        DYING = 1

    def __init__(self) -> None:
        self.state = Pacman.State.NORMAL
        self.animation = Pacman.MOVE_ANIM
        super().__init__()
        self.direction = self.choose_random_direction()
        self.animation.restart()
        self.looking = self.direction

    @property
    def spawn(self) -> Tuple[int, int]:
        """The Pac-Man spawn position

        Returns
        -------
        Tuple[int, int]
            The position
        """

        return ((Maze.width - 1) // 2, (Maze.height - 1) // 2)

    @property
    def state(self) -> State:
        """The Pac-Man state

        Returns
        -------
        State
            The state
        """

        return self._state

    @state.setter
    def state(self, value: State) -> None:
        """Set the Pac-Man state

        Parameters
        ----------
        value : State
            The new state
        """

        self._state = value
        if self._state == Pacman.State.DYING:
            self.animation = Pacman.DIE_ANIM

    @property
    def looking(self) -> Maze.Direction:
        """The Pac-Man looking direction

        Returns
        -------
        Maze.Direction
            The direction
        """

        return self._looking

    @looking.setter
    def looking(self, value: Maze.Direction) -> None:
        """Set the Pac-Man looking direction

        Parameters
        ----------
        value : Maze.Direction
            The new looking direction
        """

        self._looking = value

    @property
    def direction(self) -> Maze.Direction:
        """The Pac-Man direction

        Returns
        -------
        Maze.Direction
            The direction
        """

        return super().direction

    @direction.setter
    def direction(self, value: Maze.Direction) -> None:
        """Set the Pac-Man direction

        Parameters
        ----------
        value : Maze.Direction
            The new direction
        """

        cast(
            Callable[[Character, Maze.Direction], None],
            cast(property, Character.direction).fset
        )(self, value)
        self.animation[0]["frame"] = 8 - self.direction.value * 2

    @property
    def speed(self) -> float:
        """The Pac-Man speed

        Returns
        -------
        float
            The speed
        """

        return 3.5

    def get_frame(self) -> int:
        """Returns the actual animation frame

        Returns
        -------
        int
            The frame id
        """

        if self.state == Pacman.State.DYING:
            return 49 + super().get_frame()
        return int(40 + self.direction.value * 2 + super().get_frame())

    def choose_direction(self) -> Maze.Direction:
        """Choose a direction to follow

        Returns
        -------
        Maze.Direction
            The direction
        """

        if Maze.is_open(self.x, self.y, self.looking):
            return self.looking
        return self.direction

    def update(self, dt: int) -> None:
        """Update Pac-Man

        Parameters
        ----------
        dt : int
            The delta time in milliseconds
        """

        if self.state == Pacman.State.NORMAL:
            super().update(dt)
            if self._d and self.looking == self.direction.opposite:
                self.turn_back()
            self.animation.paused = Maze.is_closed(self.x, self.y,
                                                   self.direction)
        else:
            self.animation.increment(dt)
