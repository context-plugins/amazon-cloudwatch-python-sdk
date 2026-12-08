from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetSetAlarmState(str, Enum):
    GRANITE_SERVICE_VERSION20100801_SET_ALARM_STATE = "GraniteServiceVersion20100801.SetAlarmState"

    __str__ = str.__str__


XAmzTargetSetAlarmStateOrStr: TypeAlias = Annotated[
    XAmzTargetSetAlarmState | str, open_enum_validator(XAmzTargetSetAlarmState)
]
