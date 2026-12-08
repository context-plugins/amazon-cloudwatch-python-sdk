from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ScanBy(str, Enum):
    """Specified whether to return the newest or oldest alarm history first. Specify TimestampDescending to have the
    newest event history returned first, and specify TimestampAscending to have the oldest history returned first."""

    TIMESTAMP_DESCENDING = "TimestampDescending"
    TIMESTAMP_ASCENDING = "TimestampAscending"

    __str__ = str.__str__


ScanByOrStr: TypeAlias = Annotated[ScanBy | str, open_enum_validator(ScanBy)]
