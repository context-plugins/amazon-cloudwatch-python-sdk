from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusQueryInfo(str, Enum):
    """The status of this query. Possible values are Cancelled, Complete, Failed, Running, Scheduled, and Unknown."""

    SCHEDULED = "Scheduled"
    RUNNING = "Running"
    COMPLETE = "Complete"
    FAILED = "Failed"
    CANCELLED = "Cancelled"
    TIMEOUT = "Timeout"
    UNKNOWN = "Unknown"

    __str__ = str.__str__


StatusQueryInfoOrStr: TypeAlias = Annotated[StatusQueryInfo | str, open_enum_validator(StatusQueryInfo)]
