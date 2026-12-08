from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AnomalyDetectorStatusLogsAnomalyDetector(str, Enum):
    """Specifies the current status of the anomaly detector. To pause an anomaly detector, use the enabled parameter in
    the UpdateLogAnomalyDetector operation."""

    INITIALIZING = "INITIALIZING"
    TRAINING = "TRAINING"
    ANALYZING = "ANALYZING"
    FAILED = "FAILED"
    DELETED = "DELETED"
    PAUSED = "PAUSED"

    __str__ = str.__str__


AnomalyDetectorStatusLogsAnomalyDetectorOrStr: TypeAlias = Annotated[
    AnomalyDetectorStatusLogsAnomalyDetector | str, open_enum_validator(AnomalyDetectorStatusLogsAnomalyDetector)
]
