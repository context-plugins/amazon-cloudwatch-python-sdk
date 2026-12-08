from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutMetricStream(str, Enum):
    GRANITE_SERVICE_VERSION20100801_PUT_METRIC_STREAM = "GraniteServiceVersion20100801.PutMetricStream"

    __str__ = str.__str__


XAmzTargetPutMetricStreamOrStr: TypeAlias = Annotated[
    XAmzTargetPutMetricStream | str, open_enum_validator(XAmzTargetPutMetricStream)
]
