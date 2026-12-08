from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutLogAlarm(str, Enum):
    GRANITE_SERVICE_VERSION20100801_PUT_LOG_ALARM = "GraniteServiceVersion20100801.PutLogAlarm"

    __str__ = str.__str__


XAmzTargetPutLogAlarmOrStr: TypeAlias = Annotated[
    XAmzTargetPutLogAlarm | str, open_enum_validator(XAmzTargetPutLogAlarm)
]
