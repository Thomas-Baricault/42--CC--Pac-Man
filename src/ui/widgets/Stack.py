from abc import ABC
from typing import Any, Dict, Tuple
from .Layout import Layout
from .Widget import Widget


class Stack(Layout, ABC):
    """Base class for layouts working like a stack

    Attributes
    ----------
    gap : int
        The gap between children
    expand_x : bool
        If the layout is expanded horizontaly
    expand_y : bool
        If the layout is expanded vertically
    content_anchor : str
        The content anchor

    Methods
    -------
    add(widget, anchor = "", weigth = 0) -> None
        Add a child widget
    remove(widget) -> None
        Remove a child widget
    """

    def __init__(self, **kwargs: Any) -> None:
        self._gap: int = kwargs.pop("gap", 0)
        self._expand_x: bool = kwargs.pop("expand_x", False)
        self._expand_y: bool = kwargs.pop("expand_y", False)
        self._content_anchor: str = kwargs.pop("content_anchor", "")
        children = kwargs.pop("children", [])
        super().__init__(**kwargs)
        self._data: Dict[Widget, Tuple[str, int]] = {}
        for args in children:
            self.add(*args)

    @property
    def gap(self) -> int:
        """The gap between children

        Returns
        -------
        int
            The gap
        """

        return int(self._gap * self._global_scale)

    @gap.setter
    def gap(self, value: int) -> None:
        """Set the gap between children

        Parameters
        ----------
        value : int
            The gap
        """

        self._gap = value

    @property
    def expand_x(self) -> bool:
        """If the layout is expanded horizontaly

        Returns
        -------
        bool
            True if the widget is expanded, False otherwise
        """

        return self._expand_x

    @expand_x.setter
    def expand_x(self, value: bool) -> None:
        """Set if the layout is expanded horizontaly

        Parameters
        ----------
        value : bool
            True if the widget is expanded, False otherwise
        """

        self._expand_x = value

    @property
    def expand_y(self) -> bool:
        """If the layout is expanded vertically

        Returns
        -------
        bool
            True if the widget is expanded, False otherwise
        """

        return self._expand_y

    @expand_y.setter
    def expand_y(self, value: bool) -> None:
        """Set if the layout is expanded vertically

        Parameters
        ----------
        value : bool
            True if the widget is expanded, False otherwise
        """

        self._expand_y = value

    @property
    def content_anchor(self) -> str:
        """The content anchor

        Returns
        -------
        str
            The anchor
        """

        return self._content_anchor

    @content_anchor.setter
    def content_anchor(self, value: str) -> None:
        """Set the content anchor

        Parameters
        ----------
        value : str
            The anchor
        """

        self._content_anchor = value

    def add(self, widget: Widget, anchor: str = "", weigth: int = 0) -> None:
        """Add a child widget

        Parameters
        ----------
        widget : Widget
            The widget to add
        anchor : str
            The anchor to use for the child
        weight : int
            The weight of the widget in the layout
        """

        super().add(widget)
        self._data[widget] = (anchor, weigth)

    def remove(self, widget: Widget) -> None:
        """Remove a child widget

        Parameters
        ----------
        widget : Widget
            The widget to remove
        """

        super().remove(widget)
        del self._data[widget]
