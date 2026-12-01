from typing import Any, Dict, Tuple
from .Layout import Layout
from .Widget import Widget


class Box(Layout):
    """Layout that allow widget to be placed over others

    Methods
    -------
    place(rect, anchor = "") -> None
        Place the widget in a rect
    add(widget, anchor = "") -> None
        Add a child widget
    remove(widget) -> None
        Remove a child widget
    """

    def __init__(self, **kwargs: Any) -> None:
        children = kwargs.pop("children", [])
        super().__init__(**kwargs)
        self._data: Dict[Widget, str] = {}
        for args in children:
            self.add(*args)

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

        self._width = rect[2]
        self._height = rect[3]
        for child in self._children:
            child.place((0, 0, *self.size), self._data[child])
        super().place(rect, anchor)

    def add(self, widget: Widget, anchor: str = "") -> None:
        """Add a child widget

        Parameters
        ----------
        widget : Widget
            The widget to add
        anchor : str
            The anchor to use for the child
        """

        super().add(widget)
        self._data[widget] = anchor

    def remove(self, widget: Widget) -> None:
        """Remove a child widget

        Parameters
        ----------
        widget : Widget
            The widget to remove
        """

        super().remove(widget)
        del self._data[widget]
