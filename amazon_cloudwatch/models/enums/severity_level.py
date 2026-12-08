from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SeverityLevel(str, Enum):
    """A measure of the level of impact of the problem."""

    INFORMATIVE = "Informative"
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"

    __str__ = str.__str__


SeverityLevelOrStr: TypeAlias = Annotated[SeverityLevel | str, open_enum_validator(SeverityLevel)]
