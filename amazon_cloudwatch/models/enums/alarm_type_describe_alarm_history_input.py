from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AlarmTypeDescribeAlarmHistoryInput(str, Enum):
    COMPOSITE_ALARM = "CompositeAlarm"
    METRIC_ALARM = "MetricAlarm"
    LOG_ALARM = "LogAlarm"

    __str__ = str.__str__


AlarmTypeDescribeAlarmHistoryInputOrStr: TypeAlias = Annotated[
    AlarmTypeDescribeAlarmHistoryInput | str, open_enum_validator(AlarmTypeDescribeAlarmHistoryInput)
]
