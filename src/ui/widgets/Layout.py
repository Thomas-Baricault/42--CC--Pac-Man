from abc import ABC
from pygame import Surface
from typing import Any, List, Tuple
from .Widget import Widget


class Layout(Widget, ABC):
    """Base class for layouts

    Attributes
    ----------
    pad_x : int
        The layout horizontal pad
    pad_y : int
        The layout vertical pad

    Methods
    -------
    add(widget) -> None
        Add a child widget
    remove(widget) -> None
        Remove a child widget
    update(scale) -> None
        Update the widget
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
        self._pad_x: int = kwargs.pop("pad_x", 0)
        self._pad_y: int = kwargs.pop("pad_y", 0)
        self._children: List[Widget] = []
        for child in kwargs.pop("children", []):
            self.add(child)
        super().__init__(**kwargs)

    def __getitem__(self, i: int) -> Widget:
        """Returns the child at the given index

        Parameters
        ----------
        i : int
            The index

        Returns
        -------
        Widget
            The child widget
        """

        return self._children[i]

    @property
    def pad_x(self) -> int:
        """The layout horizontal pad

        Returns
        -------
        int
            The pad
        """

        return int(self._pad_x * self._global_scale)

    @pad_x.setter
    def pad_x(self, value: int) -> None:
        """Set the layout horizontal pad

        Parameters
        ----------
        value : int
            The pad
        """

        self._pad_x = value

    @property
    def pad_y(self) -> int:
        """The layout vertical pad

        Returns
        -------
        int
            The pad
        """

        return int(self._pad_y * self._global_scale)

    @pad_y.setter
    def pad_y(self, value: int) -> None:
        """Set the layout vertical pad

        Parameters
        ----------
        value : int
            The pad
        """

        self._pad_y = value

    def add(self, widget: Widget) -> None:
        """Add a child widget

        Parameters
        ----------
        widget : Widget
            The widget to add
        """

        if isinstance(widget._parent, Layout):
            widget._parent.remove(widget)
        widget._parent = self
        self._children.append(widget)

    def remove(self, widget: Widget) -> None:
        """Remove a child widget

        Parameters
        ----------
        widget : Widget
            The widget to remove

        Raises
        ------
        Exception
            If the widget is not a child of this layout
        """

        if widget._parent != self:
            raise Exception("this widget doesn't belong to this layout")
        self._children.remove(widget)
        widget._parent = None

    def update(self, scale: float) -> None:
        """Update the widget

        Parameters
        ----------
        scale : float
            The window scale factor
        """

        super().update(scale)
        for child in self._children:
            child.update(scale)

    def animate(self, dt: int) -> None:
        """Animate the widget

        Parameters
        ----------
        dt : int
            The delta time in milliseconds
        """

        for child in self._children:
            child.animate(dt)
        super().animate(dt)

    def render(self, origin: Tuple[int, int], surface: Surface) -> None:
        """Render the widget on a surface

        Parameters
        ----------
        origin : Tuple[int, int]
            The origin position
        surface : Surface
            The surface to render on
        """

        super().render(origin, surface)
        if self.hide:
            return
        origin = self.pos
        for child in self._children:
            child.render(origin, surface)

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

        for child in self._children:
            child.mouse_motion(pos, buttons)

    def mouse_button_down(self, pos: Tuple[int, int], button: int) -> None:
        """Handle a mouse button down event

        Parameters
        ----------
        pos : Tuple[int, int]
            The mouse position
        button : int
            The button
        """

        for child in self._children:
            child.mouse_button_down(pos, button)

    def mouse_button_up(self, pos: Tuple[int, int], button: int) -> None:
        """Handle a mouse button up event

        Parameters
        ----------
        pos : Tuple[int, int]
            The mouse position
        button : int
            The button
        """

        for child in self._children:
            child.mouse_button_up(pos, button)

    def mouse_wheel(self, delta: int) -> None:
        """Handle a mouse wheel event

        Parameters
        ----------
        delta : int
            The wheel delta
        """

        for child in self._children:
            child.mouse_wheel(delta)

    def key_down(self, key: int, mod: int) -> None:
        """Handle a key down event

        Parameters
        ----------
        key : int
            The key
        mod : int
            The modifier keys
        """

        for child in self._children:
            child.key_down(key, mod)

    def key_up(self, key: int, mod: int) -> None:
        """Handle a key up event

        Parameters
        ----------
        key : int
            The key
        mod : int
            The modifier keys
        """

        for child in self._children:
            child.key_up(key, mod)

    def key_char(self, text: str) -> None:
        """Handle a key char event

        Parameters
        ----------
        text : str
            The event text
        """

        for child in self._children:
            child.key_char(text)
