from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonCloudWatchAlarmMuteRuleApi(str, Enum):
    GRANITE_SERVICE_VERSION20100801_DELETE_ALARM_MUTE_RULE = "GraniteServiceVersion20100801.DeleteAlarmMuteRule"

    __str__ = str.__str__


XAmzTargetAmazonCloudWatchAlarmMuteRuleApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonCloudWatchAlarmMuteRuleApi | str, open_enum_validator(XAmzTargetAmazonCloudWatchAlarmMuteRuleApi)
]
