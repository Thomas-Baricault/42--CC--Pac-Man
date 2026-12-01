from __future__ import annotations
from pydantic import (BaseModel, create_model, Field, model_validator,
                      StrictInt, ValidationError)
from sys import stderr
from typing import Any, ClassVar, Dict, List
from .Model import Model


class Config(Model):
    """Representation of the config file

    Attributes
    ----------
    highscores_file_path : str
        The highscores save file path
    lives : int
        The number of life
    time_limit : int
        The level time limit
    points_per_pacgum : int
        The number of points earned for each pacgum
    points_per_super_pacgum : int
        The number of points earned for each super pacgum
    points_per_ghost : int
        The number of points earned for eating a ghost
    seed : int
        The first level seed
    levels : List[Level]
        The levels
    """

    class Level(BaseModel):
        """A single level in config

        Attributes
        ----------
        width : int
            The level width
        height : int
            The level height
        """

        width: StrictInt = Field(default=20, ge=3)
        height: StrictInt = Field(default=20, ge=3)

    _instance: ClassVar[Config | None] = None

    highscores_file_path: str = Field(default="highscores.json", min_length=1)
    lives: StrictInt = Field(default=3, ge=1)
    time_limit: StrictInt = Field(default=90, ge=1)
    points_per_pacgum: StrictInt = Field(default=10, ge=0)
    points_per_super_pacgum: StrictInt = Field(default=50, ge=0)
    points_per_ghost: StrictInt = Field(default=200, ge=0)
    seed: StrictInt = Field(default=42, ge=0)
    levels: List[Level] = Field(min_length=10)

    @model_validator(mode="before")
    @classmethod
    def _check_all(cls, data: Dict[str, Any]) -> Dict[str, Any]:
        for field, infos in cls.model_fields.items():
            if not infos.is_required():
                if field in data:
                    try:
                        create_model(
                            "TempModel",
                            field=(infos.annotation, infos)
                        ).model_validate({"field": data[field]})
                    except ValidationError:
                        data[field] = infos.default
                        print(f"Warning: invalid value for field '{field}',"
                              + f" clamped to {infos.default}", file=stderr)
                else:
                    print(f"Warning: field '{field}' not defined,"
                          + f" clamped to {infos.default}", file=stderr)
        return data
