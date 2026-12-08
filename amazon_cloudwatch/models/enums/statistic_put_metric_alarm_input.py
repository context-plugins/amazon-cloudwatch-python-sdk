from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatisticPutMetricAlarmInput(str, Enum):
    """The statistic for the metric specified in MetricName, other than percentile. For percentile statistics, use
    ExtendedStatistic. When you call PutMetricAlarm and specify a MetricName, you must specify either Statistic or
    ExtendedStatistic, but not both."""

    SAMPLE_COUNT = "SampleCount"
    AVERAGE = "Average"
    SUM = "Sum"
    MINIMUM = "Minimum"
    MAXIMUM = "Maximum"

    __str__ = str.__str__


StatisticPutMetricAlarmInputOrStr: TypeAlias = Annotated[
    StatisticPutMetricAlarmInput | str, open_enum_validator(StatisticPutMetricAlarmInput)
]
