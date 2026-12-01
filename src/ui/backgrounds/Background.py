from abc import ABC, abstractmethod
from pygame import SRCALPHA, Surface
from typing import Tuple


class Background(ABC):
    """Base class for widget backgrounds

    Methods
    -------
    update() -> None
        Update the background
    render(surface, rect) -> None
        Render the background on a surface
    """

    def __init__(self) -> None:
        self._surface: Surface = Surface((0, 0), SRCALPHA)

    @abstractmethod
    def update(self) -> None:
        """Update the background"""

        ...

    def render(self, surface: Surface,
               rect: Tuple[int, int, int, int]) -> None:
        """Render the background on a surface

        Parameters
        ----------
        surface : Surface
            The surface to draw on
        rect : Tuple[int, int, int, int]
            The render rect
        """

        if self._surface.get_size() != (rect[2], rect[3]):
            self._surface = Surface((rect[2], rect[3]), SRCALPHA)
            self.update()
        surface.blit(self._surface, (rect[0], rect[1]))
