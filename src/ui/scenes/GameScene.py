from pygame import K_DOWN, K_ESCAPE, K_LEFT, K_RIGHT, K_UP, Surface
from random import seed as reset_seed
from typing import Any, Callable, List, Tuple
from .GameOverScene import GameOverScene
from .Scene import Scene
from ..backgrounds.Fill import Fill
from ..components.TextButton import TextButton
from ..components.Title import Title
from ..widgets.Box import Box
from ..widgets.Canvas import Canvas
from ..widgets.Column import Column
from ..widgets.Image import Image
from ..widgets.Row import Row
from ..widgets.Text import Text
from ...animation.Animation import Animation
from ...animation.Keyframe import Keyframe
from ...animation.Timer import Timer
from ...models.Config import Config
from ...game.Blinky import Blinky
from ...game.Character import Character
from ...game.Cheat import Cheat
from ...game.Clyde import Clyde
from ...game.Ghost import Ghost
from ...game.Inky import Inky
from ...game.Maze import Maze
from ...game.Pacman import Pacman
from ...game.Pinky import Pinky


class GameScene(Scene):
    """The game scene

    Methods
    -------
    update(scale) -> None
        Update the scene
    animate(dt) -> None
        Animate the scene
    render(origin, surface) -> None
        Render the scene on a surface
    key_down(key, mod) -> None
        Handle a key down event
    """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        from ..scenes import HomeScene
        reset_seed()
        self._level = 0
        self._score = 0
        self._lives = Config.get().lives
        self._timer: Timer
        self._delay_timer: Timer | None = None
        self._pacman: Pacman
        self._ghosts: List[Ghost] = []
        self._score_text = Text()
        self._lives_text = Text()
        self._level_text = Text()
        self._time_text = Text()
        self._canvas = Canvas(
            size=(400, 400),
            children=[
                Text(
                    text="Ready!",
                    color=(255, 255, 0),
                    shadow=None,
                    offset_x=0,
                    offset_y=0
                )
            ]
        )
        self._message_text = Text(
            shadow=None,
            offset_x=0,
            offset_y=0
        )
        self._message = Column(
            pad_y=200,
            children=[
                (self._message_text, "s", 1)
            ]
        )
        self._popup: Column
        self._popup = Column(
            hide=True,
            background=Fill(color=(0, 0, 0, 180)),
            expand_x=True,
            expand_y=True,
            gap=32,
            children=[
                (Title(text="PAUSED"), "", 0),
                (Column(
                    gap=16,
                    children=[
                        (TextButton(
                            text="Resume",
                            callback=self._popup_hide
                        ), "", 0),
                        (TextButton(
                            text="Return to main menu",
                            callback=lambda: self.set_scene(HomeScene)
                        ), "", 0)
                    ]
                ), "", 0)
            ]
        )
        super().__init__(
            *args,
            **kwargs,
            children=[
                (Box(
                    children=[
                        (Row(
                            expand_x=True,
                            expand_y=True,
                            pad_x=52,
                            pad_y=32,
                            gap=32,
                            children=[
                                (Column(
                                    children=[(Image(name="42"), "", 0)]
                                ), "", 0),
                                (Column(
                                    expand_x=True,
                                    gap=16,
                                    children=[
                                        (Row(
                                            children=[
                                                (self._score_text, "w", 1),
                                                (self._lives_text, "", 0)
                                            ]
                                        ), "", 0),
                                        (Box(
                                            children=[
                                                (self._canvas, ""),
                                                (self._message, "")
                                            ]
                                        ), "", 1),
                                        (Row(
                                            gap=32,
                                            children=[
                                                (self._level_text, "w", 1),
                                                (self._time_text, "", 0),
                                            ]
                                        ), "", 0)
                                    ]
                                ), "", 1),
                                (Column(
                                    children=[(Image(name="42"), "", 0)]
                                ), "", 0)
                            ]
                        ), ""),
                        (Cheat.Widget(), "ne"),
                        (self._popup, "")
                    ]
                ), "", 1)
            ]
        )
        if Cheat.enabled:
            def give_extra_life() -> None:
                self._lives += 1

            Cheat.reset()
            Cheat.give_extra_life = give_extra_life
            Cheat.skip_level = self._start_level
        self._start_level()

    def update(self, scale: float) -> None:
        """Update the scene

        Parameters
        ----------
        scale : float
            The window scale factor
        """

        super().update(scale)
        self._score_text.text = f"Score: {self._score}"
        self._lives_text.text = f"Lives: {self._lives}"
        self._level_text.text = f"Level: {self._level}"
        self._time_text.text = f"Time: {self._timer.remaining // 1000}"

    def animate(self, dt: int) -> None:
        """Animate the scene

        Parameters
        ----------
        dt : int
            The delta time in milliseconds
        """

        super().animate(dt)
        if self._message.hide and self._popup.hide:
            if self._delay_timer:
                self._delay_timer.increment(dt)
            elif Maze.animation == Maze.WALLS_BLINK:
                Maze.update(dt)
            else:
                self._pacman.update(dt)
                if self._pacman.state == Pacman.State.NORMAL:
                    if Cheat.timer_freezed is False:
                        self._timer.increment(dt)
                    Maze.update(dt)
                    if Cheat.ghosts_freezed is False:
                        for ghost in self._ghosts:
                            ghost.update(dt)
                    for ghost in self._ghosts:
                        if Character.contact(ghost, self._pacman, 4):
                            if (ghost.state == Ghost.State.CHASE
                                    and Cheat.invincibility is False):
                                self._delay_timer = Timer(1000, self._die)
                            elif ghost.state == Ghost.State.SCATTER:
                                self._score += Config.get().points_per_ghost
                                self._pacman.hide = True
                                ghost.hide = True
                                self._delay_timer = Timer(1000, self._restore)
                    if Maze.take_super_pacgum(self._pacman.box):
                        self._score += Config.get().points_per_super_pacgum
                        for ghost in self._ghosts:
                            ghost.state = Ghost.State.SCATTER
                    elif Maze.take_pacgum(self._pacman.box):
                        self._score += Config.get().points_per_pacgum
                    if Maze.check_win():
                        self._delay_timer = Timer(1000, self._win)

    def render(self, origin: Tuple[int, int], surface: Surface) -> None:
        """Render the scene on a surface

        Parameters
        ----------
        origin : Tuple[int, int]
            The origin position
        surface : Surface
            The surface to render on
        """

        self._canvas.canvas.fill((0, 0, 0))
        Maze.render(self._canvas.canvas)
        self._pacman.render(self._canvas.canvas)
        for ghost in self._ghosts:
            ghost.render(self._canvas.canvas)
        super().render(origin, surface)

    def key_down(self, key: int, mod: int) -> None:
        """Handle a key down event

        Parameters
        ----------
        key : int
            The key
        mod : int
            The modifier keys
        """

        super().key_down(key, mod)
        if self._message.hide:
            if key == K_ESCAPE:
                self._popup.hide = not self._popup.hide
            elif self._popup.hide:
                if key == K_UP:
                    self._pacman.looking = Maze.Direction.NORTH
                elif key == K_RIGHT:
                    self._pacman.looking = Maze.Direction.EAST
                elif key == K_DOWN:
                    self._pacman.looking = Maze.Direction.SOUTH
                elif key == K_LEFT:
                    self._pacman.looking = Maze.Direction.WEST

    def _start_level(self) -> None:
        config = Config.get()
        if self._level == len(config.levels):
            self.set_scene(GameOverScene, True, self._score)
            return
        Maze.generate(self._level)
        self._canvas.res = (
            Maze.width * Maze.CELL_SIZE + 4,
            Maze.height * Maze.CELL_SIZE + 4
        )
        self._restart_level()
        self._level += 1

    def _restart_level(self) -> None:
        if self._lives == 0:
            self._show_message(
                "Game over",
                (255, 0, 0),
                lambda: self.set_scene(GameOverScene, False, self._score)
            )
        else:
            self._delay_timer = None
            self._timer = Timer(
                Config.get().time_limit * 1000 + 100,
                lambda: self._show_message(
                    "Time up",
                    (255, 0, 0),
                    self._die
                )
            )
            self._pacman = Pacman()
            self._ghosts = [
                type(self._pacman)
                for type in [Inky, Clyde, Blinky, Pinky]
            ]
            self._show_message("Ready!", (255, 255, 0), None)

    def _show_message(self, text: str, color: Tuple[int, int, int],
                      callback: Callable[[], None] | None) -> None:
        self._message_text.text = text
        self._message_text.color = color
        self._message.hide = False
        self._message.animation = Animation(
            duration=2000,
            keyframes=[
                (1, Keyframe(hide=True))
            ],
            callback=callback
        )

    def _restore(self) -> None:
        self._pacman.hide = False
        for ghost in self._ghosts:
            if ghost.hide:
                ghost.state = Ghost.State.TO_SPAWN
                ghost.hide = False
        self._delay_timer = None

    def _die(self) -> None:
        def restart() -> None:
            self._lives -= 1
            self._restart_level()
        self._pacman.state = Pacman.State.DYING
        self._pacman.animation.callback = restart
        self._delay_timer = None

    def _win(self) -> None:
        Maze.animation = Maze.WALLS_BLINK
        Maze.animation.callback = self._start_level
        Maze.animation.restart()
        self._delay_timer = None

    def _popup_hide(self) -> None:
        self._popup.hide = True
