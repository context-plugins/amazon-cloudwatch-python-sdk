from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatisticAmazonCloudWatchAmazonCloudwatchApiApi(str, Enum):
    SAMPLE_COUNT = "SampleCount"
    AVERAGE = "Average"
    SUM = "Sum"
    MINIMUM = "Minimum"
    MAXIMUM = "Maximum"

    __str__ = str.__str__


StatisticAmazonCloudWatchAmazonCloudwatchApiApiOrStr: TypeAlias = Annotated[
    StatisticAmazonCloudWatchAmazonCloudwatchApiApi | str,
    open_enum_validator(StatisticAmazonCloudWatchAmazonCloudwatchApiApi),
]
