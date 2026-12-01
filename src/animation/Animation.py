from typing import Callable, List, Tuple
from .Keyframe import Keyframe
from .utils import linear, TimingFn


class Animation:
    """Class that simulate an animation

    Attributes
    ----------
    duration : int
        The animation duration
    repeated : bool
        If the animation is repeated
    timing_fn : TimingFn
        The animation timing function
    callback : Callable[[], None] | None
        The animation callback
    paused : bool
        If the animation is paused
    current : Keyframe
        The current keyframe

    Methods
    -------
    add(p, keyframe) -> None
        Add a keyframe to the animation
    increment(dt) -> None
        Increment the animation by a given amount of milliseconds
    restart() -> None
        Restart the animation
    set(t) -> None
        Set the animation current timing
    """

    def __init__(self, duration: int = 1000, repeated: bool = False,
                 paused: bool = False, timing_fn: TimingFn = linear,
                 callback: Callable[[], None] | None = None,
                 keyframes: List[Tuple[float, Keyframe]] = []) -> None:
        """
        Parameters
        ----------
        duration : int
            The animation duration in milliseconds
        repeated : bool
            If the animation is repeated
        paused : bool
            If the animation is paused
        timing_fn : TimingFn
            The timing function to use
        callback : Callable[[], None] | None
            The function to call when the animation ends
        keyframes : List[Tuple[float, Keyframe]]
            The animation keyframes
        """

        self._t = 0
        self._keyframes: List[Tuple[float, Keyframe]] = []
        self._duration = duration
        self._repeated = repeated
        self._paused = paused
        self._timing_fn = timing_fn
        self._callback = callback
        for args in keyframes:
            self.add(*args)
        self._update()

    def __getitem__(self, i: int) -> Keyframe:
        """Returns the keyframe at a given index

        Parameters
        ----------
        i : int
            The keyframe index

        Returns
        -------
        Keyframe
            The keyframe
        """

        return self._keyframes[i][1]

    @property
    def duration(self) -> int:
        """The animation duration

        Returns
        -------
        int
            The duration in milliseconds
        """

        return self._duration

    @duration.setter
    def duration(self, value: int) -> None:
        """Set the animation duration

        Parameters
        ----------
        value : int
            The duration in milliseconds
        """

        if value != self._duration:
            self._duration = value
            self._t = min(self._t, self._duration)

    @property
    def repeated(self) -> bool:
        """If the animation is repeated

        Returns
        -------
        bool
            True if the animation is repeated, False otherwise
        """

        return self._repeated

    @repeated.setter
    def repeated(self, value: bool) -> None:
        """Set if the animation is repeated

        Parameters
        ----------
        value : bool
            True if the animation is repeated, False otherwise
        """

        self._repeated = value

    @property
    def timing_fn(self) -> TimingFn:
        """The animation timing function

        Returns
        -------
        TimingFn
            The timing function
        """

        return self._timing_fn

    @timing_fn.setter
    def timing_fn(self, value: TimingFn) -> None:
        """Set the animation timing function

        Parameters
        ----------
        value : TimingFn
            The timing function
        """

        self._timing_fn = value

    @property
    def callback(self) -> Callable[[], None] | None:
        """The animation callback

        Returns
        -------
        Callable[[], None] | None
            The callback
        """

        return self._callback

    @callback.setter
    def callback(self, value: Callable[[], None] | None) -> None:
        """Set the animation callback

        Parameters
        ----------
        value : Callable[[], None] | None
            The callback
        """

        self._callback = value

    @property
    def paused(self) -> bool:
        """If the animation is paused

        Returns
        -------
        bool
            True if the animation is paused, False otherwise
        """

        return self._paused

    @paused.setter
    def paused(self, value: bool) -> None:
        """Set if the animation is paused

        Parameters
        ----------
        value : bool
            True if the animation is paused, False otherwise
        """

        self._paused = value

    @property
    def current(self) -> Keyframe:
        """The current keyframe

        Returns
        -------
        Keyframe
            The keyframe
        """

        return self._current

    def add(self, p: float, keyframe: Keyframe) -> None:
        """Add a keyframe to the animation

        Parameters
        ----------
        p : float
            The position of the keyframe (between 0 and 1)
        keyframe : Keyframe
            The keyframe to add
        """

        i = 0
        while i < len(self._keyframes) and self._keyframes[i][0] <= p:
            i += 1
        self._keyframes = (self._keyframes[:i] + [(p, keyframe)]
                           + self._keyframes[i:])

    def increment(self, dt: int) -> None:
        """Increment the animation by a given amount of milliseconds

        Parameters
        ----------
        dt : int
            The number of milliseconds
        """

        if self._paused is False:
            if self._repeated:
                self._t += dt
                if self._t > self._duration:
                    self._t %= self._duration
                    if self._callback:
                        self._callback()
            elif self._t != self._duration:
                self._t = min(self._t + dt, self._duration)
                if self._t == self._duration and self._callback:
                    self._callback()
            self._update()

    def restart(self) -> None:
        """Restart the animation"""

        self._t = 0
        self._update()

    def set(self, t: int) -> None:
        """Set the animation current timing

        Parameters
        ----------
        t : int
            The timing in milliseconds
        """

        self._t = t
        self._update()

    def _update(self) -> None:
        if not self._keyframes:
            self._current = Keyframe()
        else:
            p = self._timing_fn(self._t / self._duration)
            i = 0
            while i < len(self._keyframes) and self._keyframes[i][0] <= p:
                i += 1
            if i == 0:
                self._current = Keyframe.interpolation(
                    Keyframe(),
                    self._keyframes[0][1],
                    p / self._keyframes[0][0]
                )
            elif i == len(self._keyframes):
                self._current = self._keyframes[-1][1]
            else:
                self._current = Keyframe.interpolation(
                    self._keyframes[i - 1][1],
                    self._keyframes[i][1],
                    (p - self._keyframes[i - 1][0])
                    / (self._keyframes[i][0] - self._keyframes[i - 1][0])
                )
