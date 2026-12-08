from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DurationUnitWindow(str, Enum):
    """The unit of time for the exclusion window duration. Valid values: MINUTE, HOUR, DAY, MONTH."""

    MINUTE = "MINUTE"
    HOUR = "HOUR"
    DAY = "DAY"
    MONTH = "MONTH"

    __str__ = str.__str__


DurationUnitWindowOrStr: TypeAlias = Annotated[DurationUnitWindow | str, open_enum_validator(DurationUnitWindow)]
