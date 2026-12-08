from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListAlarmMuteRules(str, Enum):
    GRANITE_SERVICE_VERSION20100801_LIST_ALARM_MUTE_RULES = "GraniteServiceVersion20100801.ListAlarmMuteRules"

    __str__ = str.__str__


XAmzTargetListAlarmMuteRulesOrStr: TypeAlias = Annotated[
    XAmzTargetListAlarmMuteRules | str, open_enum_validator(XAmzTargetListAlarmMuteRules)
]
