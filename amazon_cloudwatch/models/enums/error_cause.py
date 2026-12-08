from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ErrorCause(str, Enum):
    """The error cause when the status is ERROR."""

    FILE_NOT_FOUND = "FILE_NOT_FOUND"
    METHOD_NOT_FOUND = "METHOD_NOT_FOUND"
    LINE_NOT_EXECUTABLE = "LINE_NOT_EXECUTABLE"
    OVERLOADED_METHODS = "OVERLOADED_METHODS"
    LANGUAGE_MISMATCH = "LANGUAGE_MISMATCH"
    RUNTIME_ERROR = "RUNTIME_ERROR"

    __str__ = str.__str__


ErrorCauseOrStr: TypeAlias = Annotated[ErrorCause | str, open_enum_validator(ErrorCause)]
