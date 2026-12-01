from pygame import SRCALPHA, Surface
from pygame.transform import scale
from typing import Any, Tuple
from .Simple import Simple


class Canvas(Simple):
    """A canvas widget

    Attributes
    ----------
    res : Tuple[int, int]
        The canvas resolution
    canvas : Surface
        The surface of the canvas

    Methods
    -------
    update(scale) -> None
        Update the widget
    place(rect, anchor = "") -> None
        Place the widget in a rect
    """

    def __init__(self, **kwargs: Any) -> None:
        self._res: Tuple[int, int] = kwargs.pop("res", (0, 0))
        super().__init__(**kwargs)
        self._canvas: Surface = Surface(self._res, SRCALPHA)

    @property
    def res(self) -> Tuple[int, int]:
        """The canvas resolution

        Returns
        -------
        Tuple[int, int]
            The resolution
        """

        return self._res

    @res.setter
    def res(self, value: Tuple[int, int]) -> None:
        """Set the canvas resolution

        Parameters
        ----------
        value : Tuple[int, int]
            The resolution
        """

        if value != self._res:
            self._res = value
            self._canvas = Surface(self._res, SRCALPHA)

    @property
    def canvas(self) -> Surface:
        """The surface of the canvas

        Returns
        -------
        Surface
            The surface
        """

        return self._canvas

    def update(self, scale: float) -> None:
        """Update the widget

        Parameters
        ----------
        scale : float
            The window scale factor
        """

        super().update(scale)
        self._width = int(self.res[0] * self.scale)
        self._height = int(self.res[1] * self.scale)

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

        if self._res[0] and self._res[1]:
            ratio = self.res[0] / self.res[1]
            if rect[3] * ratio >= rect[2]:
                self._width = rect[2]
                self._height = int(rect[2] / ratio)
            else:
                self._width = int(rect[3] * ratio)
                self._height = rect[3]
        super().place(rect, anchor)

    def _render_content(self) -> None:
        scale(self._canvas, self.size, self._surface)
