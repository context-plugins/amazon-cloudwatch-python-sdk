from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonCloudWatchMetricFilterApi(str, Enum):
    LOGS_20140328_DELETE_METRIC_FILTER = "Logs_20140328.DeleteMetricFilter"

    __str__ = str.__str__


XAmzTargetAmazonCloudWatchMetricFilterApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonCloudWatchMetricFilterApi | str, open_enum_validator(XAmzTargetAmazonCloudWatchMetricFilterApi)
]
