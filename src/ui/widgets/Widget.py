from abc import ABC, abstractmethod
from pygame import Surface
from typing import Any, Tuple
from ..backgrounds.Background import Background
from ...animation.Animation import Animation


class Widget(ABC):
    """Base class for widgets

    Attributes
    ----------
    hide : bool
        If the widget is hidden
    background : Background | None
        The background of the widget
    animation : Animation
        The animation of the widget
    x : int
        The x coordinate of the widget
    y : int
        The y coordinate of the widget
    width : int
        The width of the widget
    height : int
        The height of the widget
    pos : Tuple[int, int]
        The position of the widget
    size : Tuple[int, int]
        The size of the widget
    rect : Tuple[int, int, int, int]
        The rect of the widget

    Methods
    -------
    pos_in(pos) -> bool
        Check if a position is in the widget
    update(scale) -> None
        Update the widget
    place(rect, anchor = "") -> None
        Place the widget in a rect
    animate(dt) -> None
        Animate the scene
    render(origin, surface) -> None
        Render the scene on a surface
    mouse_motion(pos, buttons) -> None
        Handle a mouse motion event
    mouse_button_down(pos, button) -> None
        Handle a mouse button down event
    mouse_button_up(pos, button) -> None
        Handle a mouse button up event
    mouse_wheel(delta) -> None
        Handle a mouse wheel event
    key_down(key, mod) -> None
        Handle a key down event
    key_up(key, mod) -> None
        Handle a key up event
    key_char(text) -> None
        Handle a key char event
    """

    def __init__(self, **kwargs: Any) -> None:
        self._parent: Widget | None = None
        self._global_scale: float = 1
        self._hide: bool = kwargs.pop("hide", False)
        self._background: Background | None = kwargs.pop("background", None)
        self._animation: Animation = kwargs.pop("animation", Animation())
        self._x = 0
        self._y = 0
        self._width = 0
        self._height = 0

    @property
    def hide(self) -> bool:
        """If the widget is hidden

        Returns
        -------
        bool
            True if the widget is hidden, False otherwise
        """

        if "hide" in self.animation.current:
            return bool(self.animation.current["hide"])
        return self._hide

    @hide.setter
    def hide(self, value: bool) -> None:
        """Set if the widget is hidden

        Parameters
        ----------
        value : bool
            True if the widget is hidden, False otherwise
        """

        self._hide = value

    @property
    def background(self) -> Background | None:
        """The background of the widget

        Returns
        -------
        Background | None
            The background
        """

        return self._background

    @background.setter
    def background(self, value: Background | None) -> None:
        """Set the background of the widget

        Parameters
        ----------
        value : Background | None
            The new background
        """

        self._background = value

    @property
    def animation(self) -> Animation:
        """The animation of the widget

        Returns
        -------
        Animation
            The animation
        """

        return self._animation

    @animation.setter
    def animation(self, value: Animation) -> None:
        """Set the animation of the widget

        Parameters
        ----------
        value : Animation
            The new animation
        """

        self._animation = value

    @property
    def x(self) -> int:
        """The x coordinate of the widget

        Returns
        -------
        int
            The x coordinate
        """

        return (self._x + int(int(self.animation.current.get("x", 0))
                * self._global_scale))

    @property
    def y(self) -> int:
        """The y coordinate of the widget

        Returns
        -------
        int
            The y coordinate
        """

        return (self._y + int(int(self.animation.current.get("y", 0))
                * self._global_scale))

    @property
    def width(self) -> int:
        """The width of the widget

        Returns
        -------
        int
            The width
        """

        return self._width

    @property
    def height(self) -> int:
        """The height of the widget

        Returns
        -------
        int
            The height
        """

        return self._height

    @property
    def pos(self) -> Tuple[int, int]:
        """The position of the widget

        Returns
        -------
        Tuple[int, int]
            The position
        """

        return (self.x, self.y)

    @property
    def size(self) -> Tuple[int, int]:
        """The size of the widget

        Returns
        -------
        Tuple[int, int]
            The size
        """

        return (self.width, self.height)

    @property
    def rect(self) -> Tuple[int, int, int, int]:
        """The rect of the widget

        Returns
        -------
        Tuple[int, int, int, int]
            The rect
        """

        return (*self.pos, *self.size)

    def pos_in(self, pos: Tuple[int, int]) -> bool:
        """Check if a position is in the widget

        Parameters
        ----------
        pos : Tuple[int, int]
            The position to check

        Returns
        -------
        bool
            True if the position is in the widget, False otherwise
        """

        rect = self.rect
        return (rect[0] <= pos[0] < rect[0] + rect[2] and
                rect[1] <= pos[1] < rect[1] + rect[3])

    @abstractmethod
    def update(self, scale: float) -> None:
        """Update the widget

        Parameters
        ----------
        scale : float
            The window scale factor
        """

        self._global_scale = scale
        self._width = 0
        self._height = 0

    def place(self, rect: Tuple[int, int, int, int],
              anchor: str = "") -> None:
        """Place the widget in a rect

        Parameters
        ----------
        rect : Tuple[int, int, int, int]
            The rect to place in
        anchor : str
            The widget anchor
        """

        if 'w' in anchor:
            self._x = rect[0]
        elif 'e' in anchor:
            self._x = rect[0] + rect[2] - self.width
        else:
            self._x = rect[0] + (rect[2] - self.width) // 2
        if 'n' in anchor:
            self._y = rect[1]
        elif 's' in anchor:
            self._y = rect[1] + rect[3] - self.height
        else:
            self._y = rect[1] + (rect[3] - self.height) // 2

    def animate(self, dt: int) -> None:
        """Animate the widget

        Parameters
        ----------
        dt : int
            The delta time in milliseconds
        """

        self.animation.increment(dt)

    def render(self, origin: Tuple[int, int], surface: Surface) -> None:
        """Render the widget on a surface

        Parameters
        ----------
        origin : Tuple[int, int]
            The origin position
        surface : Surface
            The surface to render on
        """

        self._x += origin[0]
        self._y += origin[1]
        if self.hide:
            return
        if self.background:
            self.background.render(surface, self.rect)

    def mouse_motion(self, pos: Tuple[int, int],
                     buttons: Tuple[int, int, int]) -> None:
        """Handle a mouse motion event

        Parameters
        ----------
        pos : Tuple[int, int]
            The mouse position
        buttons : Tuple[int, int, int]
            The state of the buttons
        """

        ...

    def mouse_button_down(self, pos: Tuple[int, int], button: int) -> None:
        """Handle a mouse button down event

        Parameters
        ----------
        pos : Tuple[int, int]
            The mouse position
        button : int
            The button
        """

        ...

    def mouse_button_up(self, pos: Tuple[int, int], button: int) -> None:
        """Handle a mouse button up event

        Parameters
        ----------
        pos : Tuple[int, int]
            The mouse position
        button : int
            The button
        """

        ...

    def mouse_wheel(self, delta: int) -> None:
        """Handle a mouse wheel event

        Parameters
        ----------
        delta : int
            The wheel delta
        """

        ...

    def key_down(self, key: int, mod: int) -> None:
        """Handle a key down event

        Parameters
        ----------
        key : int
            The key
        mod : int
            The modifier keys
        """

        ...

    def key_up(self, key: int, mod: int) -> None:
        """Handle a key up event

        Parameters
        ----------
        key : int
            The key
        mod : int
            The modifier keys
        """

        ...

    def key_char(self, text: str) -> None:
        """Handle a key char event

        Parameters
        ----------
        text : str
            The event text
        """

        ...
