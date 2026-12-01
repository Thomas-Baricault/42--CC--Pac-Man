from abc import ABC
from pygame import BLEND_RGBA_MULT, SRCALPHA, Surface
from typing import Any, Tuple
from .Widget import Widget
from ..utils import Color


class Simple(Widget, ABC):
    """Base class for simple widgets

    Attributes
    ----------
    scale : float
        The widget scale
    offset_x : int
        The widget horizontal offset
    offset_y : int
        The widget vertical offset
    shadow : Color | None
        The widget shadow color

    Methods
    -------
    render(origin, surface) -> None
        Render the scene on a surface
    """

    def __init__(self, **kwargs: Any) -> None:
        self._scale: float = kwargs.pop("scale", 1)
        self._offset_x: int = kwargs.pop("offset_x", 0)
        self._offset_y: int = kwargs.pop("offset_y", 0)
        self._shadow: Color | None = kwargs.pop("shadow", None)
        super().__init__(**kwargs)
        self._surface: Surface = Surface((0, 0), SRCALPHA)
        self._shadow_mask: Surface = Surface((0, 0), SRCALPHA)

    @property
    def scale(self) -> float:
        """The widget scale

        Returns
        -------
        float
            The scale
        """

        return self._scale * self._global_scale

    @scale.setter
    def scale(self, value: float) -> None:
        """Set the widget scale

        Parameters
        ----------
        value : float
            The scale
        """

        self._scale = value

    @property
    def offset_x(self) -> int:
        """The widget horizontal offset

        Returns
        -------
        int
            The offset
        """

        return int((self._offset_x + self.animation.current.get("offset_x", 0))
                   * self.scale)

    @property
    def offset_y(self) -> int:
        """The widget vertical offset

        Returns
        -------
        int
            The offset
        """

        return int((self._offset_y + self.animation.current.get("offset_x", 0))
                   * self.scale)

    @property
    def shadow(self) -> Color | None:
        """The widget shadow color

        Returns
        -------
        Color | None
            The shadow color
        """

        return self._shadow

    @shadow.setter
    def shadow(self, value: Color | None) -> None:
        """Set the widget shadow color

        Parameters
        ----------
        value : Color | None
            The shadow color
        """

        self._shadow = value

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
        if self._surface.get_size() != self.size:
            self._surface = Surface(self.size, SRCALPHA)
        if self._shadow_mask.get_size() != self._surface.get_size():
            self._shadow_mask = Surface(self.size, SRCALPHA)
        self._surface.fill((0, 0, 0, 0))
        self._render_content()
        pos = self.pos
        if self.shadow:
            self._shadow_mask.fill(self.shadow)
            self._shadow_mask.blit(self._surface, (0, 0),
                                   special_flags=BLEND_RGBA_MULT)
            surface.blit(self._shadow_mask, pos)
        surface.blit(self._surface, (
            pos[0] + self.offset_x,
            pos[1] + self.offset_y
        ))

    def _render_content(self) -> None:
        ...
