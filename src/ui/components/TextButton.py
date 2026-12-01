from typing import Callable, cast
from ..widgets.Button import Button
from ..widgets.Text import Text


class TextButton(Button, Text):
    """A text button widget

    Attributes
    ----------
    text : str
        The button text
    """

    @property
    def text(self) -> str:
        """The button text

        Returns
        -------
        str
            The text
        """

        if self.focused:
            return f"[{super().text}]"
        return f" {super().text} "

    @text.setter
    def text(self, value: str) -> None:
        """Set the button text

        Parameters
        ----------
        value : str
            The new text
        """

        cast(
            Callable[[Text, str], None],
            cast(property, Text.text).fset
        )(self, value)
