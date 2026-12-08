from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStopMetricStreams(str, Enum):
    GRANITE_SERVICE_VERSION20100801_STOP_METRIC_STREAMS = "GraniteServiceVersion20100801.StopMetricStreams"

    __str__ = str.__str__


XAmzTargetStopMetricStreamsOrStr: TypeAlias = Annotated[
    XAmzTargetStopMetricStreams | str, open_enum_validator(XAmzTargetStopMetricStreams)
]
