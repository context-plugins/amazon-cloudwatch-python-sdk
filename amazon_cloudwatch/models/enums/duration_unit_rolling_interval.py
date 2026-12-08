from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DurationUnitRollingInterval(str, Enum):
    """Specifies the rolling interval unit."""

    MINUTE = "MINUTE"
    HOUR = "HOUR"
    DAY = "DAY"
    MONTH = "MONTH"

    __str__ = str.__str__


DurationUnitRollingIntervalOrStr: TypeAlias = Annotated[
    DurationUnitRollingInterval | str, open_enum_validator(DurationUnitRollingInterval)
]
