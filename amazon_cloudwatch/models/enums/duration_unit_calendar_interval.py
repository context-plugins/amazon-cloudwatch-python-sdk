from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DurationUnitCalendarInterval(str, Enum):
    """Specifies the calendar interval unit."""

    MINUTE = "MINUTE"
    HOUR = "HOUR"
    DAY = "DAY"
    MONTH = "MONTH"

    __str__ = str.__str__


DurationUnitCalendarIntervalOrStr: TypeAlias = Annotated[
    DurationUnitCalendarInterval | str, open_enum_validator(DurationUnitCalendarInterval)
]
