from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutMetricFilter(str, Enum):
    LOGS_20140328_PUT_METRIC_FILTER = "Logs_20140328.PutMetricFilter"

    __str__ = str.__str__


XAmzTargetPutMetricFilterOrStr: TypeAlias = Annotated[
    XAmzTargetPutMetricFilter | str, open_enum_validator(XAmzTargetPutMetricFilter)
]
