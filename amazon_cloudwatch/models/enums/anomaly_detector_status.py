from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AnomalyDetectorStatus(str, Enum):
    """Specifies whether the anomaly detector is currently active. To change its status, use the enabled parameter in
    the UpdateLogAnomalyDetector operation."""

    INITIALIZING = "INITIALIZING"
    TRAINING = "TRAINING"
    ANALYZING = "ANALYZING"
    FAILED = "FAILED"
    DELETED = "DELETED"
    PAUSED = "PAUSED"

    __str__ = str.__str__


AnomalyDetectorStatusOrStr: TypeAlias = Annotated[
    AnomalyDetectorStatus | str, open_enum_validator(AnomalyDetectorStatus)
]
