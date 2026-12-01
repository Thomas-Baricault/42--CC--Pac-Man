from pygame import Surface
from pygame.image import load
from pygame.transform import scale_by
from typing import Dict, List, Tuple
from typing_extensions import Self


class SpriteSheet:
    """Representation of a spritesheet

    Methods
    -------
    size(scale = 1) -> Tuple[int, int]
        Returns the size of a tile of the spritesheet with a given scale
    render(surface, pos, scale = 1, id = 0) -> None
        Render a tile on a surface

    Class Methods
    -------------
    register(name, spritesheet) -> None
        Register a spritesheet
    get(name) -> SpriteSheet
        Returns a registered spritesheet
    """

    _all: Dict[str, Self] = {}

    @classmethod
    def register(cls, name: str, spritesheet: Self) -> None:
        """Register a spritesheet

        Parameters
        ----------
        name : str
            The spritesheet name
        spritesheet : SpriteSheet
            The spritesheet to register
        """

        cls._all[name] = spritesheet

    @classmethod
    def get(cls, name: str) -> Self:
        """Returns a registered spritesheet

        Parameters
        ----------
        name : str
            The name of the spritesheet to retrieve

        Returns
        -------
        Sprite
            The registered spritesheet
        """

        return cls._all[name]

    def __init__(self, path: str, size: Tuple[int, int]) -> None:
        """
        Parameters
        ----------
        path : str
            The path of the image file to read
        size : Tuple[int, int]
            The size of a single tile of the spritesheet
        """

        self._spritesheet = load(path).convert_alpha()
        self._size = size
        self._width = self._spritesheet.get_size()[0] // size[0]
        self._height = self._spritesheet.get_size()[1] // size[1]
        self._ref: List[Surface] = [
            self._spritesheet.subsurface((size[0] * x, size[1] * y, *size))
            for y in range(self._height)
            for x in range(self._width)
        ]
        self._scales: Dict[float, List[Surface]] = {}

    def __getitem__(self, scale: float) -> List[Surface]:
        """Returns a list surface corresponding to the scaled tiles of the
        spritesheet

        Parameters
        ----------
        scale : float
            The scale of the spritesheet

        Returns
        -------
        List[Surface]
            The list of surfaces
        """

        if scale not in self._scales:
            self._scales[scale] = [
                scale_by(surface, scale)
                for surface in self._ref
            ]
        return self._scales[scale]

    def size(self, scale: float = 1) -> Tuple[int, int]:
        """Returns the size of a tile of the spritesheet with a given scale

        Parameters
        ----------
        scale : float
            The scale of the spritesheet

        Returns
        -------
        Tuple[int, int]
            The size
        """

        return self[scale][0].get_size()

    def render(self, surface: Surface, pos: Tuple[int, int], scale: float = 1,
               id: int = 0) -> None:
        """Render a tile on a surface

        Parameters
        ----------
        surface: Surface
            The surface to draw on
        pos: Tuple[int, int]
            The sprite position
        scale : float
            The scale of the sprite
        id : int
            The id of the tile to render
        """

        surface.blit(self[scale][id], pos)
