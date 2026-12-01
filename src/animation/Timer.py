from typing import Callable


class Timer:
    """Representation of a timer

    Attributes
    ----------
    elapsed : int
        The elapsed time
    remaining : int
        The remaining time
    ended : bool
        If the time is elapsed

    Methods
    -------
    increment(dt) -> None
        Increment the timer by a given amount of time
    """

    def __init__(self, duration: int, callback: Callable[[], None]) -> None:
        """
        Parameters
        ----------
        duration : int
            The timer duration
        callback : Callable[[], None]
            The function to call when the time is elapsed
        """

        self._elapsed = 0
        self._duration = duration
        self._callback = callback

    @property
    def elapsed(self) -> int:
        """The elapsed time

        Returns
        -------
        int
            The time in milliseconds
        """

        return self._elapsed

    @property
    def remaining(self) -> int:
        """The remaining time

        Returns
        -------
        int
            The time in milliseconds
        """

        return self._duration - self._elapsed

    @property
    def ended(self) -> bool:
        """If the time is elapsed

        Returns
        -------
        bool
            True is the time is elapsed, False otherwise
        """

        return self._elapsed == self._duration

    def increment(self, dt: int) -> None:
        """Increment the timer by a given amount of time

        Parameters
        ----------
        dt : int
            The time in milliseconds
        """

        self._elapsed = min(self._elapsed + dt, self._duration)
        if self.ended:
            self._callback()
