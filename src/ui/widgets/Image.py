from __future__ import annotations
from typing import Any, Dict
from .Simple import Simple
from ...assets.Sprite import Sprite


class Image(Simple):
    """An image widget

    Attributes
    ----------
    STYLE : Dict[str, Any]
        The base style of the widget

    Methods
    -------
    update(scale) -> None
        Update the widget
    """

    STYLE: Dict[str, Any] = {
        "offset_x": -1,
        "offset_y": -1,
        "scale": 3,
        "shadow": (0, 0, 0, 180),
    }

    def __init__(self, **kwargs: Any) -> None:
        kwargs = {**Image.STYLE, **kwargs}
        self._sprite = Sprite.get(kwargs.pop("name", ""))
        super().__init__(**kwargs)

    def update(self, scale: float) -> None:
        """Update the widget

        Parameters
        ----------
        scale : float
            The window scale factor
        """

        super().update(scale)
        self._width, self._height = self._sprite.size(self.scale)

    def _render_content(self) -> None:
        self._sprite.render(self._surface, (0, 0), self.scale)
