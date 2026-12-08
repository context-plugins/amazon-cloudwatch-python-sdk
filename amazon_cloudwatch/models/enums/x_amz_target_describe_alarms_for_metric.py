from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeAlarmsForMetric(str, Enum):
    GRANITE_SERVICE_VERSION20100801_DESCRIBE_ALARMS_FOR_METRIC = "GraniteServiceVersion20100801.DescribeAlarmsForMetric"

    __str__ = str.__str__


XAmzTargetDescribeAlarmsForMetricOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeAlarmsForMetric | str, open_enum_validator(XAmzTargetDescribeAlarmsForMetric)
]
