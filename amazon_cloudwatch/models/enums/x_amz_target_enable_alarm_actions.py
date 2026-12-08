from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetEnableAlarmActions(str, Enum):
    GRANITE_SERVICE_VERSION20100801_ENABLE_ALARM_ACTIONS = "GraniteServiceVersion20100801.EnableAlarmActions"

    __str__ = str.__str__


XAmzTargetEnableAlarmActionsOrStr: TypeAlias = Annotated[
    XAmzTargetEnableAlarmActions | str, open_enum_validator(XAmzTargetEnableAlarmActions)
]
