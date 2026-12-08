from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteLogAnomalyDetector(str, Enum):
    LOGS_20140328_DELETE_LOG_ANOMALY_DETECTOR = "Logs_20140328.DeleteLogAnomalyDetector"

    __str__ = str.__str__


XAmzTargetDeleteLogAnomalyDetectorOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteLogAnomalyDetector | str, open_enum_validator(XAmzTargetDeleteLogAnomalyDetector)
]
