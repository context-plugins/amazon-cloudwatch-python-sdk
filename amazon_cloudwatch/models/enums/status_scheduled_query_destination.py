from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusScheduledQueryDestination(str, Enum):
    """The processing status of the destination delivery."""

    IN_PROGRESS = "IN_PROGRESS"
    CLIENT_ERROR = "CLIENT_ERROR"
    FAILED = "FAILED"
    COMPLETE = "COMPLETE"

    __str__ = str.__str__


StatusScheduledQueryDestinationOrStr: TypeAlias = Annotated[
    StatusScheduledQueryDestination | str, open_enum_validator(StatusScheduledQueryDestination)
]
