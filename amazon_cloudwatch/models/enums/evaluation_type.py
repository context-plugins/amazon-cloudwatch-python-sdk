from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EvaluationType(str, Enum):
    """Displays whether this budget report is for a period-based SLO or a request-based SLO."""

    PERIOD_BASED = "PeriodBased"
    REQUEST_BASED = "RequestBased"

    __str__ = str.__str__


EvaluationTypeOrStr: TypeAlias = Annotated[EvaluationType | str, open_enum_validator(EvaluationType)]
