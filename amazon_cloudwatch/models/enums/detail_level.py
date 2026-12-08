from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DetailLevel(str, Enum):
    """The level of details of the audit findings. Supported values: BRIEF, DETAILED."""

    BRIEF = "BRIEF"
    DETAILED = "DETAILED"

    __str__ = str.__str__


DetailLevelOrStr: TypeAlias = Annotated[DetailLevel | str, open_enum_validator(DetailLevel)]
