from typing import Tuple
from .Stack import Stack


class Row(Stack):
    """A layout that place widgets in a row

    Methods
    -------
    update(scale) -> None
        Update the widget
    place(rect, anchor = "") -> None
        Place the widget in a rect
    """

    def update(self, scale: float) -> None:
        """Update the widget

        Parameters
        ----------
        scale : float
            The window scale factor
        """

        super().update(scale)
        self._width = self.pad_x * 2
        self._height = 0
        for child in self._children:
            self._width += child._width + self.gap
            self._height = max(child._height, self._height)
        if self._children:
            self._width -= self.gap
        self._height += self.pad_y * 2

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

        if self.expand_y:
            self._height = rect[3]
        width = self._width
        weights = sum([d[1] for d in self._data.values()])
        if weights > 0:
            space = max((rect[2] - self._width) / weights, 0)
        else:
            space = 0
        if self.expand_x or weights:
            self._width = rect[2]
        x = self.pad_x
        if weights == 0:
            if self.content_anchor == "e":
                x += self._width - width
            elif self.content_anchor == "":
                x += (self._width - width) // 2
        for child in self._children:
            r = (
                x,
                self.pad_y,
                child._width + int(space * self._data[child][1]),
                self._height - self.pad_y * 2
            )
            child.place(r, self._data[child][0])
            x += r[2] + self.gap
        super().place(rect, anchor)
