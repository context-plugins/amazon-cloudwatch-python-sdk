from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonCloudWatchAnomalyDetectorApi(str, Enum):
    GRANITE_SERVICE_VERSION20100801_DELETE_ANOMALY_DETECTOR = "GraniteServiceVersion20100801.DeleteAnomalyDetector"

    __str__ = str.__str__


XAmzTargetAmazonCloudWatchAnomalyDetectorApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonCloudWatchAnomalyDetectorApi | str,
    open_enum_validator(XAmzTargetAmazonCloudWatchAnomalyDetectorApi),
]
