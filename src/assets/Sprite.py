from __future__ import annotations
from pygame import Surface
from pygame.image import load
from pygame.transform import scale_by
from typing import Dict, Tuple


class Sprite:
    """Representation of sprite

    Methods
    -------
    size(scale = 1) -> Tuple[int, int]
        Returns the size of the sprite with a given scale
    render(surface, pos, scale = 1) -> None
        Render the sprite on a surface

    Class Methods
    -------------
    register(name, sprite) -> None
        Register a sprite
    get(name) -> Sprite
        Returns a registered sprite
    """

    _all: Dict[str, Sprite] = {}

    @classmethod
    def register(cls, name: str, sprite: Sprite) -> None:
        """Register a sprite

        Parameters
        ----------
        name : str
            The sprite name
        sprite : Sprite
            The sprite to register
        """

        cls._all[name] = sprite

    @classmethod
    def get(cls, name: str) -> Sprite:
        """Returns a registered sprite

        Parameters
        ----------
        name : str
            The name of the sprite to retrieve

        Returns
        -------
        Sprite
            The registered sprite
        """

        return cls._all[name]

    def __init__(self, path: str) -> None:
        """
        Parameters
        ----------
        path : str
            The path of the image file to read
        """

        self._scales: Dict[float, Surface] = {1: load(path).convert_alpha()}

    def __getitem__(self, scale: float) -> Surface:
        """Returns a surface corresponding to the scaled sprite

        Parameters
        ----------
        scale : float
            The scale of the sprite

        Returns
        -------
        Surface
            The surface
        """

        if scale not in self._scales:
            self._scales[scale] = scale_by(self._scales[1], scale)
        return self._scales[scale]

    def size(self, scale: float = 1) -> Tuple[int, int]:
        """Returns the size of the sprite with a given scale

        Parameters
        ----------
        scale : float
            The scale of the sprite

        Returns
        -------
        Tuple[int, int]
            The size
        """

        return self[scale].get_size()

    def render(self, surface: Surface, pos: Tuple[int, int],
               scale: float = 1) -> None:
        """Render the sprite on a surface

        Parameters
        ----------
        surface: Surface
            The surface to draw on
        pos: Tuple[int, int]
            The sprite position
        scale : float
            The scale of the sprite
        """

        surface.blit(self[scale], pos)
