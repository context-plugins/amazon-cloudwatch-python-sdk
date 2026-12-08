from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ExecutionStatusTriggerHistoryRecord(str, Enum):
    """The execution status of the scheduled query run."""

    RUNNING = "Running"
    INVALID_QUERY = "InvalidQuery"
    COMPLETE = "Complete"
    FAILED = "Failed"
    TIMEOUT = "Timeout"

    __str__ = str.__str__


ExecutionStatusTriggerHistoryRecordOrStr: TypeAlias = Annotated[
    ExecutionStatusTriggerHistoryRecord | str, open_enum_validator(ExecutionStatusTriggerHistoryRecord)
]
