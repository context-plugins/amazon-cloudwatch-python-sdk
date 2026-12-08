from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DurationUnit(str, Enum):
    """Specifies the rolling interval unit."""

    MINUTE = "MINUTE"
    HOUR = "HOUR"
    DAY = "DAY"
    MONTH = "MONTH"

    __str__ = str.__str__


DurationUnitOrStr: TypeAlias = Annotated[DurationUnit | str, open_enum_validator(DurationUnit)]
