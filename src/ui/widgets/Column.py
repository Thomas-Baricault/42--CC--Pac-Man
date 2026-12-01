from typing import Tuple
from .Stack import Stack


class Column(Stack):
    """A layout that place widgets in a column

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
        self._width = 0
        self._height = self.pad_y * 2
        for child in self._children:
            self._width = max(child._width, self._width)
            self._height += child._height + self.gap
        self._width += self.pad_x * 2
        if self._children:
            self._height -= self.gap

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

        if self.expand_x:
            self._width = rect[2]
        height = self._height
        weights = sum([d[1] for d in self._data.values()])
        if weights > 0:
            space = max((rect[3] - self._height) / weights, 0)
        else:
            space = 0
        if self.expand_y or weights:
            self._height = rect[3]
        y = self.pad_y
        if weights == 0:
            if self.content_anchor == "e":
                y += self._height - height
            elif self.content_anchor == "":
                y += (self._height - height) // 2
        for child in self._children:
            r = (
                self.pad_x,
                y,
                self._width - self.pad_x * 2,
                child._height + int(space * self._data[child][1])
            )
            child.place(r, self._data[child][0])
            y += r[3] + self.gap
        super().place(rect, anchor)
