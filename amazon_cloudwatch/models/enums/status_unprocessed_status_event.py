from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusUnprocessedStatusEvent(str, Enum):
    """The status that failed to be processed."""

    READY = "READY"
    ERROR = "ERROR"
    ACTIVE = "ACTIVE"
    DISABLED = "DISABLED"

    __str__ = str.__str__


StatusUnprocessedStatusEventOrStr: TypeAlias = Annotated[
    StatusUnprocessedStatusEvent | str, open_enum_validator(StatusUnprocessedStatusEvent)
]
