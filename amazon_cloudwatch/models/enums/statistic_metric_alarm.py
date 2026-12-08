from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatisticMetricAlarm(str, Enum):
    """The statistic for the metric associated with the alarm, other than percentile. For percentile statistics, use
    ExtendedStatistic."""

    SAMPLE_COUNT = "SampleCount"
    AVERAGE = "Average"
    SUM = "Sum"
    MINIMUM = "Minimum"
    MAXIMUM = "Maximum"

    __str__ = str.__str__


StatisticMetricAlarmOrStr: TypeAlias = Annotated[StatisticMetricAlarm | str, open_enum_validator(StatisticMetricAlarm)]
