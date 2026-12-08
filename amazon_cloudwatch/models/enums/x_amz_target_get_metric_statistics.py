from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetMetricStatistics(str, Enum):
    GRANITE_SERVICE_VERSION20100801_GET_METRIC_STATISTICS = "GraniteServiceVersion20100801.GetMetricStatistics"

    __str__ = str.__str__


XAmzTargetGetMetricStatisticsOrStr: TypeAlias = Annotated[
    XAmzTargetGetMetricStatistics | str, open_enum_validator(XAmzTargetGetMetricStatistics)
]
