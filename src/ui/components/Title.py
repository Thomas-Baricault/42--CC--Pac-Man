from typing import Any, Dict
from ..widgets.Text import Text


class Title(Text):
    """A title text widget

    Attributes
    ----------
    STYLE : Dict[str, Any]
        The default widget style
    """

    STYLE: Dict[str, Any] = {
        "font": "pacman_font",
        "scale": 3,
        "shadow": None,
        "spacing": 0,
    }

    def __init__(self, **kwargs: Any) -> None:
        kwargs = {**Title.STYLE, **kwargs}
        super().__init__(**kwargs)
