from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FailedReason(str, Enum):
    """The reason why this status event could not be processed, such as throttling or validation errors."""

    THROTTLED = "THROTTLED"
    INTERNAL_ERROR = "INTERNAL_ERROR"
    VALIDATION_ERROR = "VALIDATION_ERROR"

    __str__ = str.__str__


FailedReasonOrStr: TypeAlias = Annotated[FailedReason | str, open_enum_validator(FailedReason)]
