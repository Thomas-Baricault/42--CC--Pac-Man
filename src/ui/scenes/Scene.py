from abc import ABC
from pygame import K_TAB, KMOD_SHIFT
from typing import Any, Callable, List
from ..widgets.Column import Column
from ..widgets.Focusable import Focusable
from ..widgets.Layout import Layout
from ..widgets.Widget import Widget


class Scene(Column, ABC):
    """Base class for scenes

    Attributes
    ----------
    close_window : Callable[[], None]
        The function to call to close the window
    set_scene : Callable[..., None]
        The function to call to change the scene

    Methods
    -------
    key_down(key, mod) -> None
        Handle a key down event
    """

    def __init__(self, close_window: Callable[[], None],
                 set_scene: Callable[..., None], *args: Any,
                 **kwargs: Any) -> None:
        """
        Parameters
        ----------
        close_window : Callable[[], None]
            The function to call to close the window
        set_scene : Callable[..., None]
            The function to call to change the scene
        """

        super().__init__(
            **kwargs,
            expand_x=True,
            expand_y=True
        )
        self._close_window = close_window
        self._set_scene = set_scene

    @property
    def close_window(self) -> Callable[[], None]:
        """The function to call to close the window

        Returns
        -------
        Callable[[], None]
            The function
        """

        return self._close_window

    @property
    def set_scene(self) -> Callable[..., None]:
        """The function to call to change the scene

        Returns
        -------
        Callable[..., None]
            The function
        """

        return self._set_scene

    def key_down(self, key: int, mod: int) -> None:
        """Handle a key down event

        Parameters
        ----------
        key : int
            The key
        mod : int
            The modifier keys
        """

        super().key_down(key, mod)
        if key == K_TAB:
            def search(widget: Widget) -> None:
                if isinstance(widget, Focusable):
                    focusables.append(widget)
                if isinstance(widget, Layout):
                    for child in widget._children:
                        search(child)

            focusables: List[Focusable] = []
            search(self)
            if focusables:
                focusables = sorted(
                    focusables,
                    key=lambda x: x.tab_index if x.tab_index else 2147483647
                )
                i = 0
                while i < len(focusables):
                    if focusables[i].focused:
                        break
                    i += 1
                if i == len(focusables):
                    i = -(mod & KMOD_SHIFT == 0)
                else:
                    focusables[i].focused = False
                if mod & KMOD_SHIFT:
                    focusables[i - 1].focused = True
                else:
                    focusables[(i + 1) % len(focusables)].focused = True
