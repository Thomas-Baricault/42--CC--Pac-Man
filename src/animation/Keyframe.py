from __future__ import annotations
from typing import Any, Dict, Generator, Iterable


class Keyframe:
    """Representation of an animation keyframe

    Methods
    -------
    get(key, default) -> Any
        Returns the value at given key if exists, and the given default value
        otherwise

    Class Methods
    -------------
    interpolation(a, b, p) -> Any
        Returns the interpolaton between 2 values
    """

    @classmethod
    def interpolation(cls, a: Any, b: Any, p: float) -> Any:
        """Returns the interpolaton between 2 values

        Parameters
        ----------
        a : Any
            The first value
        b : Any
            The second value
        p : float
            The interpolation parameter, the closer it is to 0, the more a is
            used, and the closer it is to 1, the more b is used
        """

        if isinstance(a, bool) or isinstance(a, str):
            return b if p == 1 else a
        if isinstance(a, int):
            return a + int((b - a) * p)
        if isinstance(a, float):
            return a + (b - a) * p
        if isinstance(a, tuple):
            return tuple(Keyframe.interpolation(va, vb, p)
                         for va, vb in Keyframe._fill_zip(a, b))
        if isinstance(a, Keyframe):
            res = cls()
            for key in set(a._data.keys()).union(b._data.keys()):
                if key in a._data:
                    va = a._data[key]
                else:
                    va = type(b._data[key])()
                if key in b._data:
                    vb = b._data[key]
                else:
                    vb = type(a._data[key])()
                res[key] = cls.interpolation(va, vb, p)
            return res
        if callable(a):
            return Keyframe.interpolation(a(p), b(p), p)
        raise Exception("unsupported type")

    @staticmethod
    def _fill_zip(a: Iterable[Any],
                  b: Iterable[Any]) -> Generator[Any, None, None]:
        ia = iter(a)
        ib = iter(b)
        while True:
            va = next(ia, None)
            vb = next(ib, None)
            if va is None:
                if vb is None:
                    break
                yield type(vb)(), vb
            elif vb is None:
                if va is None:
                    break
                yield va, type(va)()
            else:
                yield va, vb

    def __init__(self, **kwargs: Any) -> None:
        self._data: Dict[str, Any] = kwargs

    def __str__(self) -> str:
        s = "[Keyframe]"
        for key, value in self._data.items():
            s += f"\n{key} = {value}"
        return s

    def __getitem__(self, key: str) -> Any:
        return self._data[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self._data[key] = value

    def __contains__(self, key: str) -> bool:
        return key in self._data

    def get(self, key: str, default: Any) -> Any:
        """Returns the value at given key if exists, and the given default
        value otherwise

        Parameters
        ----------
        key : str
            The key
        default : Any
            The default value
        """

        if key in self._data:
            return self._data[key]
        return default
