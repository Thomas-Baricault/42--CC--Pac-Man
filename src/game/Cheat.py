from pygame import K_g, K_i, K_l, K_s, K_t
from typing import Any, Callable
from ..ui.widgets.Column import Column
from ..ui.widgets.Text import Text


class Cheat:
    """Class for cheat managment

    Attributes
    ----------
    enabled
        If cheat mode is enabled
    ghosts_freezed
        If ghosts are freezed
    timer_freezed
        If timer is freezed
    invincibility
        If Pac-Man is invincible
    give_extra_life : Callable[[], None] | None
        Function to add an extra life
    skip_level : Callable[[], None] | None
        Function to skip a level

    Class Methods
    -------------
    init(enabled) -> None
        Initialize if cheat mode is enabled
    reset() -> None
        Reset cheat parameters
    """

    enabled = False
    ghosts_freezed = False
    timer_freezed = False
    invincibility = False
    give_extra_life: Callable[[], None] | None = None
    skip_level: Callable[[], None] | None = None

    class Widget(Column):
        """The cheat informations frame

        Methods
        -------
        key_up(key, mod) -> None
            Handle a key up event
        """

        def __init__(self, **kwargs: Any) -> None:
            if Cheat.enabled:
                self._ghosts_freeze_text = Text(
                    text="[g] Freeze the ghosts",
                    color=(255, 255, 0),
                    scale=0.8
                )
                self._invincibility_text = Text(
                    text="[i] Turn on invincibility",
                    color=(255, 255, 0),
                    scale=0.8
                )
                self._timer_freeze_text = Text(
                    text="[t] Freeze the timer",
                    color=(255, 255, 0),
                    scale=0.8
                )
                super().__init__(
                    **kwargs,
                    gap=8,
                    pad_x=8,
                    pad_y=8,
                    children=[
                        (self._ghosts_freeze_text, "w", 0),
                        (self._invincibility_text, "w", 0),
                        (Text(
                            text="[l] Add an extra life",
                            color=(255, 255, 0),
                            scale=0.8
                        ), "w", 0),
                        (Text(
                            text="[s] Skip the level",
                            color=(255, 255, 0),
                            scale=0.8
                        ), "w", 0),
                        (self._timer_freeze_text, "w", 0)
                    ]
                )
            else:
                super().__init__(**kwargs)

        def key_up(self, key: int, mod: int) -> None:
            """Handle a key up event

            Parameters
            ----------
            key : int
                The key
            mod : int
                The modifier keys
            """

            super().key_up(key, mod)
            if Cheat.enabled:
                if key == K_g:
                    Cheat.ghosts_freezed = not Cheat.ghosts_freezed
                    self._ghosts_freeze_text.text = f"[f] \
{'Unfreeze' if Cheat.ghosts_freezed else 'Freeze'} ghosts"
                elif key == K_i:
                    Cheat.invincibility = not Cheat.invincibility
                    self._invincibility_text.text = f"[i] Turn \
{'off' if Cheat.invincibility else 'on'} invincibility"
                elif key == K_l and Cheat.give_extra_life:
                    Cheat.give_extra_life()
                elif key == K_s and Cheat.skip_level:
                    Cheat.skip_level()
                elif key == K_t:
                    Cheat.timer_freezed = not Cheat.timer_freezed
                    self._timer_freeze_text.text = f"[f] \
{'Unfreeze' if Cheat.timer_freezed else 'Freeze'} the timer"

    @classmethod
    def init(cls, enabled: bool) -> None:
        """Initialize if cheat mode is enabled

        Parameters
        ----------
        enabled : bool
            True if cheat mode is enabled, False otherwise
        """

        cls.enabled = enabled

    @classmethod
    def reset(cls) -> None:
        """Reset cheat parameters"""

        cls.invincibility = False
        cls.ghosts_freezed = False
        cls.give_extra_life = None
        cls.skip_level = None
