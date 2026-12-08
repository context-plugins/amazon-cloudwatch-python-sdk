from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutAlarmMuteRule(str, Enum):
    GRANITE_SERVICE_VERSION20100801_PUT_ALARM_MUTE_RULE = "GraniteServiceVersion20100801.PutAlarmMuteRule"

    __str__ = str.__str__


XAmzTargetPutAlarmMuteRuleOrStr: TypeAlias = Annotated[
    XAmzTargetPutAlarmMuteRule | str, open_enum_validator(XAmzTargetPutAlarmMuteRule)
]
