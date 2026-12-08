from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetAlarmMuteRule(str, Enum):
    GRANITE_SERVICE_VERSION20100801_GET_ALARM_MUTE_RULE = "GraniteServiceVersion20100801.GetAlarmMuteRule"

    __str__ = str.__str__


XAmzTargetGetAlarmMuteRuleOrStr: TypeAlias = Annotated[
    XAmzTargetGetAlarmMuteRule | str, open_enum_validator(XAmzTargetGetAlarmMuteRule)
]
