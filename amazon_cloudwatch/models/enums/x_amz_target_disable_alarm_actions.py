from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDisableAlarmActions(str, Enum):
    GRANITE_SERVICE_VERSION20100801_DISABLE_ALARM_ACTIONS = "GraniteServiceVersion20100801.DisableAlarmActions"

    __str__ = str.__str__


XAmzTargetDisableAlarmActionsOrStr: TypeAlias = Annotated[
    XAmzTargetDisableAlarmActions | str, open_enum_validator(XAmzTargetDisableAlarmActions)
]
