from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStartMetricStreams(str, Enum):
    GRANITE_SERVICE_VERSION20100801_START_METRIC_STREAMS = "GraniteServiceVersion20100801.StartMetricStreams"

    __str__ = str.__str__


XAmzTargetStartMetricStreamsOrStr: TypeAlias = Annotated[
    XAmzTargetStartMetricStreams | str, open_enum_validator(XAmzTargetStartMetricStreams)
]
