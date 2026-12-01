from typing import Callable, TypeAlias


TimingFn: TypeAlias = Callable[[float], float]


def linear(x: float) -> float:
    """A linear timing function

    Parameters
    ----------
    x : float
        The input value

    Returns
    -------
    float
        Same as the input
    """

    return x


def invert(x: float) -> float:
    """An invert timing function

    Parameters
    ----------
    x : float
        The input value

    Returns
    -------
    float
        1 - x
    """

    return 1 - x


def bounce(x: float) -> float:
    """A bounce timing function

    Parameters
    ----------
    x : float
        The input value

    Returns
    -------
    float
        The modified value
    """

    if x < 0.4:
        return 1 - (x / 0.4) ** 2
    if x < 0.7:
        return (1 - ((x - 0.4) / 0.3 * 2 - 1) ** 2) * 0.4
    if x < 0.9:
        return (1 - ((x - 0.7) / 0.2 * 2 - 1) ** 2) * 0.15
    return (1 - ((x - 0.9) / 0.1 * 2 - 1) ** 2) * 0.05


def stairs(n: int) -> Callable[[float], float]:
    """A stairs timing function factory

    Parameters
    ----------
    n : int
        The number of steps

    Returns
    -------
    Callable[[float], float]
        The created timing function
    """

    return lambda x: int(x * n) / n
