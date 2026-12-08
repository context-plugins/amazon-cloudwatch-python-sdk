from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutMetricData(str, Enum):
    GRANITE_SERVICE_VERSION20100801_PUT_METRIC_DATA = "GraniteServiceVersion20100801.PutMetricData"

    __str__ = str.__str__


XAmzTargetPutMetricDataOrStr: TypeAlias = Annotated[
    XAmzTargetPutMetricData | str, open_enum_validator(XAmzTargetPutMetricData)
]
