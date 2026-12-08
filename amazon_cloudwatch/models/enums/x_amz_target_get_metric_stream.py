from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetMetricStream(str, Enum):
    GRANITE_SERVICE_VERSION20100801_GET_METRIC_STREAM = "GraniteServiceVersion20100801.GetMetricStream"

    __str__ = str.__str__


XAmzTargetGetMetricStreamOrStr: TypeAlias = Annotated[
    XAmzTargetGetMetricStream | str, open_enum_validator(XAmzTargetGetMetricStream)
]
