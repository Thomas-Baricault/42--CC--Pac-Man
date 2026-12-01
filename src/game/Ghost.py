from abc import ABC
from enum import Enum
from pygame import Surface
from typing import Tuple
from .Character import Character
from .Maze import Maze
from .Path import Path
from ..animation import Animation, Keyframe, Timer
from ..animation.utils import stairs
from ..assets import Font
from ..models import Config


class Ghost(Character, ABC):
    """Base class for ghosts

    Attributes
    ----------
    MOVE_ANIM : Animation
        The move animation
    BLINK_ANIM : Animation
        The blink animation
    id : int
        The ghost id
    scatter : Tuple[int, int]
        The scatter position
    target : Tuple[int, int] | None
        The targeted position
    state : State
        The ghost state
    speed : float
        The ghost speed

    Methods
    -------
    get_frame() -> int
        Returns the actual animation frame
    choose_direction() -> Maze.Direction
        Choose a direction to follow
    update(dt) -> None
        Update the ghost
    render(surface) -> None
        Render the ghost on a surface
    """

    MOVE_ANIM = Animation(
        duration=250,
        repeated=True,
        timing_fn=stairs(2),
        keyframes=[
            (0, Keyframe(frame=0)),
            (0.5, Keyframe(frame=1))
        ]
    )

    BLINK_ANIM = Animation(
        duration=500,
        repeated=True,
        timing_fn=stairs(4),
        keyframes=[
            (0, Keyframe(frame=2)),
            (0.25, Keyframe(frame=3)),
            (0.5, Keyframe(frame=0)),
            (0.75, Keyframe(frame=1))
        ]
    )

    class State(Enum):
        """Enum that represent ghost states

        Values
        ------
        CHASE : 0
            The chasing state
        SCATTER : 1
            The scatter state
        TO_SPAWN : 2
            The 'go to spawn' state
        """

        CHASE = 0
        SCATTER = 1
        TO_SPAWN = 2

    def __init__(self, target: Character) -> None:
        """
        Parameters
        ----------
        target : Character
            The target to chase
        """

        super().__init__()
        self._target = target
        self._path: Path | None = None
        self.animation = self.MOVE_ANIM
        self._state = Ghost.State.CHASE
        self.state = Ghost.State.CHASE
        self._timer: Timer | None = None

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
    def scatter(self) -> Tuple[int, int]:
        """The scatter position

        Returns
        -------
        Tuple[int, int]
            The position
        """

        return (0, 0)

    @property
    def target(self) -> Tuple[int, int] | None:
        """The targeted position

        Returns
        -------
        Tuple[int, int] | None
            The position
        """

        return (0, 0)

    @property
    def state(self) -> State:
        """The ghost state

        Returns
        -------
        State
            The state
        """

        return self._state

    @state.setter
    def state(self, value: State) -> None:
        """Set the ghost state

        Parameters
        ----------
        value : State
            The new state
        """

        if (self._state == Ghost.State.TO_SPAWN and
                value == Ghost.State.SCATTER):
            return
        self._state = value
        self.animation = Ghost.MOVE_ANIM
        self._timer = None
        if self._state == Ghost.State.SCATTER:
            def restore() -> None:
                self.state = Ghost.State.CHASE
                self._timer = None

            def blink() -> None:
                self.animation = Ghost.BLINK_ANIM
                self._timer = Timer(2500, restore)

            self._path = Path((self.x, self.y), self.spawn)
            self._timer = Timer(5500, blink)
        elif self._state == Ghost.State.TO_SPAWN:
            self._path = Path((self.x, self.y), self.spawn)
            self.turn_back()

    @property
    def speed(self) -> float:
        """The ghost speed

        Returns
        -------
        float
            The speed
        """

        if self._state == Ghost.State.SCATTER:
            return 2
        else:
            return 2.5

    def get_frame(self) -> int:
        """Returns the actual animation frame

        Returns
        -------
        int
            The frame id
        """

        if self._state == Ghost.State.CHASE:
            return (8 * self.id + self.direction.value * 2
                    + super().get_frame())
        if self._state == Ghost.State.SCATTER:
            return 36 + super().get_frame()
        if self._state == Ghost.State.TO_SPAWN:
            return 32 + self.direction.value

    def choose_direction(self) -> Maze.Direction:
        """Choose a direction to follow

        Returns
        -------
        Maze.Direction
            The direction
        """

        if self.state == Ghost.State.CHASE:
            target = self.target
            if target:
                if self._path:
                    self._path.ajust(target)
                else:
                    self._path = Path((self.x, self.y), target)
            else:
                self._path = None
        if self._path:
            if self._path.length == 0:
                self._path = None
            else:
                direction = self._path.next()
                if self._path.ended:
                    self._path = None
                return direction
        return self.choose_random_direction()

    def update(self, dt: int) -> None:
        """Update the ghost

        Parameters
        ----------
        dt : int
            The delta time in milliseconds
        """

        super().update(dt)
        if self._timer:
            self._timer.increment(dt)
        if (self.state == Ghost.State.TO_SPAWN
                and (self.x, self.y) == self.spawn):
            self.state = Ghost.State.CHASE

    def render(self, surface: Surface) -> None:
        """Render the ghost on a surface

        Parameters
        ----------
        surface : Surface
            The surface to draw on
        """

        if self.hide:
            box = self.box
            font = Font.get("small_font")
            size = font.size()
            s = str(Config.get().points_per_ghost)
            font.write(
                surface,
                (
                    box[0] + (box[2] - ((size[0] + 1) * len(s) - 1)) // 2,
                    box[1] + (box[3] - size[1]) // 2
                ),
                1,
                s
            )
        else:
            super().render(surface)
            # if self._path:
            #     from pygame.draw import line
            #     for a, b in zip(self._path._pos[:-1], self._path._pos[1:]):
            #         line(
            #             surface,
            #             (255, 0, 0),
            #             (a[0] * Maze.CELL_SIZE + 14, a[1] * Maze.CELL_SIZE
            #              + 14),
            #             (b[0] * Maze.CELL_SIZE + 14, b[1] * Maze.CELL_SIZE
            #              + 14),
            #         )
