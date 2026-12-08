from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LastExecutionStatusScheduledQuerySummary(str, Enum):
    """The status of the most recent execution."""

    RUNNING = "Running"
    INVALID_QUERY = "InvalidQuery"
    COMPLETE = "Complete"
    FAILED = "Failed"
    TIMEOUT = "Timeout"

    __str__ = str.__str__


LastExecutionStatusScheduledQuerySummaryOrStr: TypeAlias = Annotated[
    LastExecutionStatusScheduledQuerySummary | str, open_enum_validator(LastExecutionStatusScheduledQuerySummary)
]
