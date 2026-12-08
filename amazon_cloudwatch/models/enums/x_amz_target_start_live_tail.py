from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStartLiveTail(str, Enum):
    LOGS_20140328_START_LIVE_TAIL = "Logs_20140328.StartLiveTail"

    __str__ = str.__str__


XAmzTargetStartLiveTailOrStr: TypeAlias = Annotated[
    XAmzTargetStartLiveTail | str, open_enum_validator(XAmzTargetStartLiveTail)
]
