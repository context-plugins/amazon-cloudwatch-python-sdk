from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EvaluationFrequencyVariantSefofo(str, Enum):
    """Specifies how often the anomaly detector runs and look for anomalies. Set this value according to the frequency
    that the log group receives new logs. For example, if the log group receives new log events every 10 minutes, then
    setting evaluationFrequency to FIFTEEN_MIN might be appropriate."""

    ONE_MIN = "ONE_MIN"
    FIVE_MIN = "FIVE_MIN"
    TEN_MIN = "TEN_MIN"
    FIFTEEN_MIN = "FIFTEEN_MIN"
    THIRTY_MIN = "THIRTY_MIN"
    ONE_HOUR = "ONE_HOUR"

    __str__ = str.__str__


EvaluationFrequencyVariantSefofoOrStr: TypeAlias = Annotated[
    EvaluationFrequencyVariantSefofo | str, open_enum_validator(EvaluationFrequencyVariantSefofo)
]
