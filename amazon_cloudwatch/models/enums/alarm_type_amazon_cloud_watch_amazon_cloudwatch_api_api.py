from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AlarmTypeAmazonCloudWatchAmazonCloudwatchApiApi(str, Enum):
    """The type of alarm, either metric alarm or composite alarm."""

    COMPOSITE_ALARM = "CompositeAlarm"
    METRIC_ALARM = "MetricAlarm"
    LOG_ALARM = "LogAlarm"

    __str__ = str.__str__


AlarmTypeAmazonCloudWatchAmazonCloudwatchApiApiOrStr: TypeAlias = Annotated[
    AlarmTypeAmazonCloudWatchAmazonCloudwatchApiApi | str,
    open_enum_validator(AlarmTypeAmazonCloudWatchAmazonCloudwatchApiApi),
]
