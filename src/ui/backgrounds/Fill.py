from typing import Any
from .Background import Background
from ..utils import Color


class Fill(Background):
    """A background filled with a color

    Attributes
    ----------
    color() -> Color
        The fill color

    Methods
    -------
    update() -> None
        Update the background
    """

    def __init__(self, **kwargs: Any) -> None:
        self._color: Color = kwargs.pop("color", (0, 0, 0, 0))
        super().__init__(**kwargs)

    @property
    def color(self) -> Color:
        """The fill color

        Returns
        -------
        Color
            The color
        """

        return self._color

    @color.setter
    def color(self, value: Color) -> None:
        """Set the fill color

        Parameters
        ----------
        value : Color
            The new color
        """

        self._color = value

    def update(self) -> None:
        """Update the background"""

        self._surface.fill(self.color)
