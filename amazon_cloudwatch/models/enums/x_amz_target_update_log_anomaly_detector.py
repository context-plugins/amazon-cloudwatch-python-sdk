from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateLogAnomalyDetector(str, Enum):
    LOGS_20140328_UPDATE_LOG_ANOMALY_DETECTOR = "Logs_20140328.UpdateLogAnomalyDetector"

    __str__ = str.__str__


XAmzTargetUpdateLogAnomalyDetectorOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateLogAnomalyDetector | str, open_enum_validator(XAmzTargetUpdateLogAnomalyDetector)
]
