from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetMetricData(str, Enum):
    GRANITE_SERVICE_VERSION20100801_GET_METRIC_DATA = "GraniteServiceVersion20100801.GetMetricData"

    __str__ = str.__str__


XAmzTargetGetMetricDataOrStr: TypeAlias = Annotated[
    XAmzTargetGetMetricData | str, open_enum_validator(XAmzTargetGetMetricData)
]
