from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BudgetStatus(str, Enum):
    """The status of this SLO, as it relates to the error budget for the entire time interval. OK means that the SLO had
    remaining budget above the warning threshold, as of the time that you specified in TimeStamp. WARNING means that the
    SLO's remaining budget was below the warning threshold, as of the time that you specified in TimeStamp. BREACHED
    means that the SLO's budget was exhausted, as of the time that you specified in TimeStamp. INSUFFICIENT_DATA means
    that the specified start and end times were before the SLO was created, or that attainment data is missing."""

    OK = "OK"
    WARNING = "WARNING"
    BREACHED = "BREACHED"
    INSUFFICIENT_DATA = "INSUFFICIENT_DATA"

    __str__ = str.__str__


BudgetStatusOrStr: TypeAlias = Annotated[BudgetStatus | str, open_enum_validator(BudgetStatus)]
