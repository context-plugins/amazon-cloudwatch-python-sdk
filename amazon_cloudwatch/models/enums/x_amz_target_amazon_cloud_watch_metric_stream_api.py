from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonCloudWatchMetricStreamApi(str, Enum):
    GRANITE_SERVICE_VERSION20100801_DELETE_METRIC_STREAM = "GraniteServiceVersion20100801.DeleteMetricStream"

    __str__ = str.__str__


XAmzTargetAmazonCloudWatchMetricStreamApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonCloudWatchMetricStreamApi | str, open_enum_validator(XAmzTargetAmazonCloudWatchMetricStreamApi)
]
