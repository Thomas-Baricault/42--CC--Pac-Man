from pygame import (QUIT, quit, KEYDOWN, KEYUP, MOUSEBUTTONDOWN, MOUSEBUTTONUP,
                    MOUSEMOTION, MOUSEWHEEL, RESIZABLE, SRCALPHA, Surface,
                    TEXTINPUT, VIDEORESIZE)
from pygame.event import get as event_get
from pygame.key import set_repeat
from pygame.time import Clock
from pygame.display import flip, set_caption, set_icon, set_mode
from typing import Any, Tuple, Type
from .scenes.HomeScene import HomeScene
from .scenes.Scene import Scene
from ..assets.Sprite import Sprite


class Window:
    """Representation of the game window

    Methods
    -------
    close() -> None
        Close the window
    run() -> None
        Start the game loop
    """

    def __init__(self, title: str = "Pac-Man",
                 size: Tuple[int, int] = (800, 600), fps: int = 60) -> None:
        """
        Parameters
        ----------
        title : str
            The window title
        size : Tuple[int, int]
            The window size
        fps : int
            The game framerate
        """

        self._screen = set_mode(size, RESIZABLE)
        set_caption(title)
        set_repeat(500, 100)
        self._ref = size
        self._scale = 1
        self._clock = Clock()
        self._fps = fps
        self._surface: Surface | None = None

    def close(self) -> None:
        """Close the window"""

        self._running = False

    def run(self) -> None:
        """Start the game loop"""

        set_icon(Sprite.get("icon")[1])
        self._set_scene(HomeScene)
        self._running = True
        while self._running:
            dt = self._clock.tick(self._fps)
            self._handle_events()
            if (self._surface is None
                    or self._surface.get_size() != self._screen.get_size()):
                self._surface = Surface(self._screen.get_size(), SRCALPHA)
            self._scene.update(self._scale)
            self._scene.place((0, 0, *self._surface.get_size()))
            self._scene.animate(dt)
            self._surface.fill((0, 0, 0, 0))
            self._scene.render((0, 0), self._surface)
            self._screen.fill((0, 0, 0))
            self._screen.blit(self._surface, (0, 0))
            flip()
        quit()

    def _handle_events(self) -> None:
        for event in event_get():
            if event.type == QUIT:
                self.close()
            elif event.type == VIDEORESIZE:
                ratio = self._ref[0] / self._ref[1]
                if event.size[1] * ratio >= event.size[0]:
                    self._scale = event.size[0] / self._ref[0]
                else:
                    self._scale = event.size[1] * ratio / self._ref[0]
            elif event.type == MOUSEMOTION:
                self._scene.mouse_motion(event.pos, event.buttons)
            elif event.type == MOUSEBUTTONDOWN:
                self._scene.mouse_button_down(event.pos, event.button)
            elif event.type == MOUSEBUTTONUP:
                self._scene.mouse_button_up(event.pos, event.button)
            elif event.type == MOUSEWHEEL:
                self._scene.mouse_wheel(event.y)
            elif event.type == KEYDOWN:
                self._scene.key_down(event.key, event.mod)
            elif event.type == KEYUP:
                self._scene.key_up(event.key, event.mod)
            elif event.type == TEXTINPUT:
                self._scene.key_char(event.text)

    def _set_scene(self, type: Type[Scene], *args: Any, **kwargs: Any) -> None:
        self._scene = type(
            *args,
            self.close,
            lambda *args, **kwargs: self._set_scene(*args, **kwargs),
            **kwargs
        )
