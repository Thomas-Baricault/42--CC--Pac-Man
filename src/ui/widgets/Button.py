from abc import ABC
from pygame import K_RETURN
from typing import Any, Callable, cast, Tuple
from .Focusable import Focusable
from .Simple import Simple


class Button(Focusable, Simple, ABC):
    """Base class for buttons

    Attributes
    ----------
    callback : Callable[[], None] | None
        The button callback
    active : bool
        If the button is active
    focused : bool
        If the button is focused

    Methods
    -------
    update(scale) -> None
        Update the widget
    mouse_motion(pos, buttons) -> None
        Handle a mouse motion event
    mouse_button_down(pos, button) -> None
        Handle a mouse button down event
    mouse_button_up(pos, button) -> None
        Handle a mouse button up event
    key_down(key, mod) -> None
        Handle a key down event
    key_up(key, mod) -> None
        Handle a key up event
    """

    def __init__(self, **kwargs: Any) -> None:
        self._callback: Callable[[], None] | None = kwargs.pop("callback",
                                                               None)
        super().__init__(**kwargs)
        self._active = False

    @property
    def callback(self) -> Callable[[], None] | None:
        """The button callback

        Returns
        -------
        Callable[[], None] | None
            The callback
        """

        return self._callback

    @callback.setter
    def callback(self, value: Callable[[], None] | None) -> None:
        """Set the button callback

        Parameters
        ----------
        value : Callable[[], None] | None
            The new callback
        """

        self._callback = value

    @property
    def active(self) -> bool:
        """If the button is active

        Returns
        -------
        bool
            True if the button is active, False otherwise
        """

        return self._active

    @active.setter
    def active(self, value: bool) -> None:
        """Set if the button is active

        Parameters
        ----------
        value : bool
            True if the button is active, False otherwise
        """

        self._active = value

    @property
    def focused(self) -> bool:
        """If the button is focused

        Returns
        -------
        bool
            True if the button is focused, False otherwise
        """

        return super().focused

    @focused.setter
    def focused(self, value: bool) -> None:
        """Set if the button is focused

        Parameters
        ----------
        value : bool
            True if the button is focused, False otherwise
        """

        cast(
            Callable[[Focusable, bool], None],
            cast(property, Focusable.focused).fset
        )(self, value)
        if self.focused is False:
            self.active = False

    def update(self, scale: float) -> None:
        """Update the widget

        Parameters
        ----------
        scale : float
            The window scale factor
        """

        super().update(scale)
        self.shadow = (0, 0, 0, 180)
        if self.active:
            self._offset_x = 0
            self._offset_y = 0
        elif self.focused:
            self._offset_x = -2
            self._offset_y = -2
        else:
            self._offset_x = -1
            self._offset_y = -1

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

        super().mouse_motion(pos, buttons)
        if self.pos_in(pos) and buttons[0]:
            self.active = True

    def mouse_button_down(self, pos: Tuple[int, int], button: int) -> None:
        """Handle a mouse button down event

        Parameters
        ----------
        pos : Tuple[int, int]
            The mouse position
        button : int
            The button
        """

        super().mouse_button_down(pos, button)
        if self.focused and button == 1:
            self.active = True

    def mouse_button_up(self, pos: Tuple[int, int], button: int) -> None:
        """Handle a mouse button up event

        Parameters
        ----------
        pos : Tuple[int, int]
            The mouse position
        button : int
            The button
        """

        super().mouse_button_up(pos, button)
        if self.focused and button == 1:
            self.active = False
            if self.callback:
                self.callback()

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
        if self.focused and key == K_RETURN:
            self.active = True

    def key_up(self, key: int, mod: int) -> None:
        """Handle a key up event

        Parameters
        ----------
        key : int
            The key
        mod : int
            The modifier keys
        """

        super().key_up(key, mod)
        if self.focused and key == K_RETURN:
            self.active = False
            if self.callback:
                self.callback()
