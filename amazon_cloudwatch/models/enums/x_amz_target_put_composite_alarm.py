from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutCompositeAlarm(str, Enum):
    GRANITE_SERVICE_VERSION20100801_PUT_COMPOSITE_ALARM = "GraniteServiceVersion20100801.PutCompositeAlarm"

    __str__ = str.__str__


XAmzTargetPutCompositeAlarmOrStr: TypeAlias = Annotated[
    XAmzTargetPutCompositeAlarm | str, open_enum_validator(XAmzTargetPutCompositeAlarm)
]
