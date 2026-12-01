from __future__ import annotations
from pygame import BLEND_RGBA_MULT, SRCALPHA, Surface
from typing import Any, Dict
from .Simple import Simple
from ..utils import Color
from ...assets.Font import Font


class Text(Simple):
    """Widget that represent a text

    Attributes
    ----------
    text : str
        The text of the widget
    font : Font
        The font of the text
    spacing : int
        The character spacing of the text
    color : Color
        The color of the text

    Methods
    -------
    update(scale) -> None
        Update the widget
    """

    STYLE: Dict[str, Any] = {
        "color": (255, 255, 255),
        "font": "retro_font",
        "offset_x": -1,
        "offset_y": -1,
        "scale": 2,
        "shadow": (0, 0, 0, 180),
    }

    def __init__(self, **kwargs: Any) -> None:
        kwargs = {**Text.STYLE, **kwargs}
        self._text: str = kwargs.pop("text", "")
        self.font = kwargs.pop("font", "")
        self._spacing: int = kwargs.pop("spacing", 1)
        self._color: Color = kwargs.pop("color", (0, 0, 0))
        self._mask: Surface | None = None
        super().__init__(**kwargs)

    @property
    def text(self) -> str:
        """The text of the widget

        Returns
        -------
        str
            The text
        """

        return self._text

    @text.setter
    def text(self, value: str) -> None:
        """Set the text of the widget

        Parameters
        ----------
        value : str
            The text
        """

        self._text = value

    @property
    def font(self) -> Font:
        """The font of the text

        Returns
        -------
        Font
            The font
        """

        return self._font

    @font.setter
    def font(self, value: str) -> None:
        """Set the font of the text

        Parameters
        ----------
        value : str
            The font name
        """

        font = Font.get(value)
        if not isinstance(font, Font):
            raise Exception("invalid font")
        self._font = font

    @property
    def spacing(self) -> int:
        """The character spacing of the text

        Returns
        -------
        int
            The character spacing
        """

        return int(self._spacing * self.scale)

    @spacing.setter
    def spacing(self, value: int) -> None:
        """Set the character spacing of the text

        Parameters
        ----------
        value : int
            The character spacing
        """

        self._spacing = value

    @property
    def color(self) -> Color:
        """The color of the text

        Returns
        -------
        Color
            The color
        """

        if "color" in self.animation.current:
            return tuple(self.animation.current["color"])
        return self._color

    @color.setter
    def color(self, value: Color) -> None:
        """Set the color of the text

        Parameters
        ----------
        value : Color
            The color
        """

        if value != self._color:
            self._color = value
            if self._mask:
                self._mask.fill(self._color)

    def update(self, scale: float) -> None:
        """Update the widget

        Parameters
        ----------
        scale : float
            The window scale factor
        """

        super().update(scale)
        size = self._font.size(self.scale)
        if len(self.text) == 0:
            self._width = 0
        else:
            self._width = int((size[0] + self.spacing) * len(self.text)
                              - self.spacing)
        self._height = size[1]

    def _render_content(self) -> None:
        if (self._mask is None or
                self._mask.get_size() != self.size):
            self._mask = Surface(self.size, SRCALPHA)
        self._mask.fill((0, 0, 0, 0))
        self._font.write(
            self._mask,
            (0, 0),
            self.scale,
            self.text,
            self.spacing
        )
        self._mask.fill(self.color, special_flags=BLEND_RGBA_MULT)
        self._surface.blit(self._mask, (0, 0))
