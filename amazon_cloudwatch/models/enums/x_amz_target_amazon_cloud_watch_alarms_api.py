from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonCloudWatchAlarmsApi(str, Enum):
    GRANITE_SERVICE_VERSION20100801_DELETE_ALARMS = "GraniteServiceVersion20100801.DeleteAlarms"

    __str__ = str.__str__


XAmzTargetAmazonCloudWatchAlarmsApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonCloudWatchAlarmsApi | str, open_enum_validator(XAmzTargetAmazonCloudWatchAlarmsApi)
]
