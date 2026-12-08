from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonCloudWatchMetricsApi(str, Enum):
    GRANITE_SERVICE_VERSION20100801_LIST_METRICS = "GraniteServiceVersion20100801.ListMetrics"

    __str__ = str.__str__


XAmzTargetAmazonCloudWatchMetricsApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonCloudWatchMetricsApi | str, open_enum_validator(XAmzTargetAmazonCloudWatchMetricsApi)
]
