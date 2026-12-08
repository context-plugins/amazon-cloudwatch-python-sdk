from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListMetricStreams(str, Enum):
    GRANITE_SERVICE_VERSION20100801_LIST_METRIC_STREAMS = "GraniteServiceVersion20100801.ListMetricStreams"

    __str__ = str.__str__


XAmzTargetListMetricStreamsOrStr: TypeAlias = Annotated[
    XAmzTargetListMetricStreams | str, open_enum_validator(XAmzTargetListMetricStreams)
]
