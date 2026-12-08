from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EvaluationTypeServiceLevelObjectiveSummary(str, Enum):
    """Displays whether this is a period-based SLO or a request-based SLO."""

    PERIOD_BASED = "PeriodBased"
    REQUEST_BASED = "RequestBased"

    __str__ = str.__str__


EvaluationTypeServiceLevelObjectiveSummaryOrStr: TypeAlias = Annotated[
    EvaluationTypeServiceLevelObjectiveSummary | str, open_enum_validator(EvaluationTypeServiceLevelObjectiveSummary)
]
