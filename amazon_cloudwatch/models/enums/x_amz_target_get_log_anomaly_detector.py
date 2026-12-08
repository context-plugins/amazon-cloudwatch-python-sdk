from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetLogAnomalyDetector(str, Enum):
    LOGS_20140328_GET_LOG_ANOMALY_DETECTOR = "Logs_20140328.GetLogAnomalyDetector"

    __str__ = str.__str__


XAmzTargetGetLogAnomalyDetectorOrStr: TypeAlias = Annotated[
    XAmzTargetGetLogAnomalyDetector | str, open_enum_validator(XAmzTargetGetLogAnomalyDetector)
]
