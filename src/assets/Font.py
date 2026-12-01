from __future__ import annotations
from pygame import Surface
from typing import Dict, Tuple
from .SpriteSheet import SpriteSheet


class Font(SpriteSheet):
    """Representation of a font

    Methods
    -------
    write(surface, pos, scale = 1, text = "", spacing = 1) -> None:
        Write a text to a surface using this font
    """

    _all: Dict[str, Font] = {}

    def write(self, surface: Surface, pos: Tuple[int, int], scale: float = 1,
              text: str = "", spacing: int = 1) -> None:
        """Write a text on a surface using this font

        Parameters
        ----------
        surface : Surface
            The surface to write on
        pos : Tuple[int, int]
            The text starting position
        scale : float
            The text scale
        text : str
            The text to write
        spacing : int
            The character spacing
        """

        for c in text:
            super().render(surface, pos, scale, ord(c) - ord(' '))
            pos = (pos[0] + self.size(scale)[0] + spacing, pos[1])
