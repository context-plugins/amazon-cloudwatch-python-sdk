from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SuppressionUnit(str, Enum):
    """Specifies whether the value of value is in seconds, minutes, or hours."""

    SECONDS = "SECONDS"
    MINUTES = "MINUTES"
    HOURS = "HOURS"

    __str__ = str.__str__


SuppressionUnitOrStr: TypeAlias = Annotated[SuppressionUnit | str, open_enum_validator(SuppressionUnit)]
