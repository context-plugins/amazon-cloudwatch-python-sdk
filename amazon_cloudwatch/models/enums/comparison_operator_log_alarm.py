from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ComparisonOperatorLogAlarm(str, Enum):
    """The arithmetic operation to use when comparing the aggregated query result and the threshold. The aggregated
    query result is used as the first operand."""

    GREATER_THAN_OR_EQUAL_TO_THRESHOLD = "GreaterThanOrEqualToThreshold"
    GREATER_THAN_THRESHOLD = "GreaterThanThreshold"
    LESS_THAN_THRESHOLD = "LessThanThreshold"
    LESS_THAN_OR_EQUAL_TO_THRESHOLD = "LessThanOrEqualToThreshold"
    LESS_THAN_LOWER_OR_GREATER_THAN_UPPER_THRESHOLD = "LessThanLowerOrGreaterThanUpperThreshold"
    LESS_THAN_LOWER_THRESHOLD = "LessThanLowerThreshold"
    GREATER_THAN_UPPER_THRESHOLD = "GreaterThanUpperThreshold"

    __str__ = str.__str__


ComparisonOperatorLogAlarmOrStr: TypeAlias = Annotated[
    ComparisonOperatorLogAlarm | str, open_enum_validator(ComparisonOperatorLogAlarm)
]
