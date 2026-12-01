from pygame import (K_0, K_9, K_a, K_BACKSPACE, K_DOWN, K_LEFT, K_RETURN,
                    K_RIGHT, KMOD_SHIFT, K_SPACE, K_UP, K_z)
from typing import Any
from ..widgets.Focusable import Focusable
from ..widgets.Simple import Simple
from ...assets.Font import Font
from ...assets.SpriteSheet import SpriteSheet


class Entry(Focusable, Simple):
    """An text entry widget

    Attributes
    ----------
    text : str
        The entry text
    length : int
        The entry max length
    cursor : int
        The entry cursor position

    Methods
    -------
    update(scale) -> None
        Update the entry
    key_down(key, mod) -> None
        Handle a key down event
    """

    def __init__(self, **kwargs: Any) -> None:
        self._text: str = kwargs.pop("text", "")
        self._length: int = kwargs.pop("length", 10)
        super().__init__(**kwargs)
        self._cursor = 0

    @property
    def text(self) -> str:
        """The entry text

        Returns
        -------
        str
            The text
        """

        return self._text

    @text.setter
    def text(self, value: str) -> None:
        """Set the entry text

        Parameters
        ----------
        value : str
            The new text
        """

        self._text = value[:self.length]

    @property
    def length(self) -> int:
        """The entry max length

        Returns
        -------
        int
            The length
        """

        return self._length

    @length.setter
    def length(self, value: int) -> None:
        """Set the entry max length

        Parameters
        ----------
        value : int
            The new length
        """

        self._length = value
        self._text = self._text[:value]

    @property
    def cursor(self) -> int:
        """The entry cursor position

        Returns
        -------
        int
            The position
        """

        return self._cursor

    @cursor.setter
    def cursor(self, value: int) -> None:
        """Set the entry cursor position

        Parameters
        ----------
        value : int
            The new position
        """

        self._cursor = min(max(value, 0), len(self.text))

    def update(self, scale: float) -> None:
        """Update the entry

        Parameters
        ----------
        scale : float
            The window scale factor
        """

        super().update(scale)
        size = SpriteSheet.get("box").size()
        if self.length == 0:
            self._width = 0
        else:
            self._width = int(((size[0] + 1) * self.length - 1) * self.scale)
        self._height = int(size[1] * self.scale)

    def _render_content(self) -> None:
        box = SpriteSheet.get("box")
        font = Font.get("retro_font")
        box_size = box.size(self.scale)
        font_size = font.size(self._scale)
        for i in range(self.length):
            if i == self.cursor:
                id = 4
            elif i < len(self.text):
                id = 2 + self.focused
            else:
                id = 0 + self.focused
            box.render(
                self._surface,
                (int((box_size[0] + self.scale) * i), 0),
                self.scale,
                id
            )
            if i < len(self.text):
                font.write(
                    self._surface,
                    (
                        (int((box_size[0] + self.scale) * i)
                         + (box_size[0] - font_size[0]) // 2),
                        (box_size[1] - font_size[1]) // 2
                    ),
                    self.scale,
                    self.text[i]
                )

    def key_down(self, key: int, mod: int) -> None:
        """Handle a key down event

        Parameters
        ----------
        key : int
            The key
        mod : int
            The modifier keys
        """

        if self.focused:
            if key == K_RETURN:
                self.focused = False
            elif key == K_BACKSPACE:
                self.text = (self.text[:max(self.cursor - 1, 0)]
                             + self.text[self.cursor:])
                self.cursor = self.cursor - 1
            elif key == K_LEFT:
                self.cursor = self.cursor - 1
            elif key == K_RIGHT:
                self.cursor = self.cursor + 1
            elif (key == K_UP or key == K_DOWN or key == K_SPACE
                  or K_a <= key <= K_z or K_0 <= key <= K_9):
                if key == K_UP or key == K_DOWN:
                    alpha = (" abcdefghijklmnopqrstuvwxyz"
                             + "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
                             + "0123456789")
                    if self.cursor == len(self.text):
                        if key == K_UP:
                            c = alpha[1]
                        else:
                            c = alpha[-1]
                    else:
                        c = self.text[self._cursor]
                        if key == K_UP:
                            c = alpha[(alpha.index(c) + 1) % len(alpha)]
                        else:
                            c = alpha[(alpha.index(c) - 1) % len(alpha)]
                elif key == K_SPACE:
                    c = ' '
                elif K_0 <= key <= K_9:
                    c = chr(ord("0") + key - K_0)
                elif mod & KMOD_SHIFT:
                    c = chr(ord("A") + key - K_a)
                else:
                    c = chr(ord("a") + key - K_a)
                if self.cursor == len(self.text):
                    self.text = self.text + c
                else:
                    self.text = (self.text[:self._cursor] + c
                                 + self.text[self._cursor + 1:])
                if key != K_UP and key != K_DOWN:
                    self.cursor = self.cursor + 1
