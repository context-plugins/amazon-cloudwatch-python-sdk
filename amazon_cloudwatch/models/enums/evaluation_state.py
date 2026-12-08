from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EvaluationState(str, Enum):
    """If the value of this field is PARTIAL_DATA, it indicates that not all the available data was able to be retrieved
    due to quota limitations. For more information, see Create alarms on Metrics Insights queries. If the value of this
    field is EVALUATION_ERROR, it indicates configuration errors in alarm setup that require review and correction.
    Refer to StateReason field of the alarm for more details. If the value of this field is EVALUATION_FAILURE, it
    indicates temporary CloudWatch issues. We recommend manual monitoring until the issue is resolved"""

    PARTIAL_DATA = "PARTIAL_DATA"
    EVALUATION_FAILURE = "EVALUATION_FAILURE"
    EVALUATION_ERROR = "EVALUATION_ERROR"

    __str__ = str.__str__


EvaluationStateOrStr: TypeAlias = Annotated[EvaluationState | str, open_enum_validator(EvaluationState)]
