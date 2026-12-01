from json import dump, loads
from pydantic import BaseModel
from typing import ClassVar, Type, TypeVar
from typing_extensions import Self


T = TypeVar("T", bound="Model")


class Model(BaseModel):
    """Base class for singleton models

    Class Methods
    -------------
    from_file(path) -> None
        Load the model from a file
    get() -> Self
        Returns the instance of the model
    to_file(path) -> None
        Save the instance to a file
    """

    _instance: ClassVar[Self | None] = None

    @classmethod
    def from_file(cls: Type[T], path: str) -> None:
        """Load the model from a file

        Parameters
        ----------
        path : str
            The path of the file

        Raises
        ------
        Exception
            If the file doesn't have a JSON extension
        """

        if not path.endswith(".json"):
            raise Exception("file must be a JSON")
        with open(path, encoding="utf8") as file:
            cls._instance = cls(**loads('\n'.join(filter(
                lambda x: not x.startswith('#'),
                file.readlines()
            ))))

    @classmethod
    def get(cls) -> Self:
        """Returns the instance of the model

        Returns
        -------
        Self
            The instance
        """

        if cls._instance is None:
            raise Exception("model not initialized")
        return cls._instance

    @classmethod
    def to_file(cls, path: str) -> None:
        """Save the instance to a file

        Parameters
        ----------
        path : str
            The file to write in

        Raises
        ------
        Exception
            If there is no instance loaded
        """

        if cls._instance is None:
            raise Exception("model not initialized")
        with open(path, "w", encoding="utf8") as file:
            dump(cls._instance.model_dump(), file, indent=4)
