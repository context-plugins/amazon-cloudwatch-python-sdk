from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutLogEvents(str, Enum):
    LOGS_20140328_PUT_LOG_EVENTS = "Logs_20140328.PutLogEvents"

    __str__ = str.__str__


XAmzTargetPutLogEventsOrStr: TypeAlias = Annotated[
    XAmzTargetPutLogEvents | str, open_enum_validator(XAmzTargetPutLogEvents)
]
