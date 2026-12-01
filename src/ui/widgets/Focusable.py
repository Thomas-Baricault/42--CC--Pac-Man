from abc import ABC
from typing import Any, Tuple
from .Widget import Widget


class Focusable(Widget, ABC):
    """Base class for focusable widgets

    Attributes
    ----------
    tab_index : int | None
        The tab index used to be selected with the tab key
    focused : bool
        If the widget is focused

    Methods
    -------
    mouse_motion(pos, buttons) -> None
        Handle a mouse motion event
    """

    def __init__(self, **kwargs: Any) -> None:
        self._tab_index: int | None = kwargs.pop("tab_index", None)
        super().__init__(**kwargs)
        self._focused = False

    @property
    def tab_index(self) -> int | None:
        """The tab index used to be selected with the tab key

        Returns
        -------
        int | None
            The tab index
        """

        return self._tab_index

    @property
    def focused(self) -> bool:
        """If the widget is focused

        Returns
        -------
        bool
            True if the widget is focused, False otherwise
        """

        return self._focused

    @focused.setter
    def focused(self, value: bool) -> None:
        """Set if the widget is focused

        Parameters
        ----------
        value : bool
            True if the widget is focused, False otherwise
        """

        self._focused = value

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

        if self.pos_in(pos):
            self.focused = True
        else:
            self.focused = False
