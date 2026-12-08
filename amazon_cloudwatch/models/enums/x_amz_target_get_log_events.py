from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetLogEvents(str, Enum):
    LOGS_20140328_GET_LOG_EVENTS = "Logs_20140328.GetLogEvents"

    __str__ = str.__str__


XAmzTargetGetLogEventsOrStr: TypeAlias = Annotated[
    XAmzTargetGetLogEvents | str, open_enum_validator(XAmzTargetGetLogEvents)
]
