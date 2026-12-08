from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonCloudWatchLogAnomalyDetectorApi(str, Enum):
    LOGS_20140328_CREATE_LOG_ANOMALY_DETECTOR = "Logs_20140328.CreateLogAnomalyDetector"

    __str__ = str.__str__


XAmzTargetAmazonCloudWatchLogAnomalyDetectorApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonCloudWatchLogAnomalyDetectorApi | str,
    open_enum_validator(XAmzTargetAmazonCloudWatchLogAnomalyDetectorApi),
]
