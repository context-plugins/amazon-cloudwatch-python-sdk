from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Statistic(str, Enum):
    """The statistic for the metric, other than percentiles. For percentile statistics, use ExtendedStatistics."""

    SAMPLE_COUNT = "SampleCount"
    AVERAGE = "Average"
    SUM = "Sum"
    MINIMUM = "Minimum"
    MAXIMUM = "Maximum"

    __str__ = str.__str__


StatisticOrStr: TypeAlias = Annotated[Statistic | str, open_enum_validator(Statistic)]
