from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EvaluationFrequencyLogsAnomalyDetector(str, Enum):
    """Specifies how often the anomaly detector runs and look for anomalies."""

    ONE_MIN = "ONE_MIN"
    FIVE_MIN = "FIVE_MIN"
    TEN_MIN = "TEN_MIN"
    FIFTEEN_MIN = "FIFTEEN_MIN"
    THIRTY_MIN = "THIRTY_MIN"
    ONE_HOUR = "ONE_HOUR"

    __str__ = str.__str__


EvaluationFrequencyLogsAnomalyDetectorOrStr: TypeAlias = Annotated[
    EvaluationFrequencyLogsAnomalyDetector | str, open_enum_validator(EvaluationFrequencyLogsAnomalyDetector)
]
