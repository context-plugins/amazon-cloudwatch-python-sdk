from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LastExecutionStatusUpdateScheduledQueryResponse(str, Enum):
    """The status of the most recent execution of the updated scheduled query."""

    RUNNING = "Running"
    INVALID_QUERY = "InvalidQuery"
    COMPLETE = "Complete"
    FAILED = "Failed"
    TIMEOUT = "Timeout"

    __str__ = str.__str__


LastExecutionStatusUpdateScheduledQueryResponseOrStr: TypeAlias = Annotated[
    LastExecutionStatusUpdateScheduledQueryResponse | str,
    open_enum_validator(LastExecutionStatusUpdateScheduledQueryResponse),
]
