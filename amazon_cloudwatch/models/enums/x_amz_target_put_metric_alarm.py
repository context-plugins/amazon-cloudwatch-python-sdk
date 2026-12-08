from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutMetricAlarm(str, Enum):
    GRANITE_SERVICE_VERSION20100801_PUT_METRIC_ALARM = "GraniteServiceVersion20100801.PutMetricAlarm"

    __str__ = str.__str__


XAmzTargetPutMetricAlarmOrStr: TypeAlias = Annotated[
    XAmzTargetPutMetricAlarm | str, open_enum_validator(XAmzTargetPutMetricAlarm)
]
