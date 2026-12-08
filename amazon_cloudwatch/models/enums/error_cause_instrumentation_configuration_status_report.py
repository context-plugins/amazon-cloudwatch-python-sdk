from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ErrorCauseInstrumentationConfigurationStatusReport(str, Enum):
    """The error cause when the status is ERROR, such as the file or method not being found."""

    FILE_NOT_FOUND = "FILE_NOT_FOUND"
    METHOD_NOT_FOUND = "METHOD_NOT_FOUND"
    LINE_NOT_EXECUTABLE = "LINE_NOT_EXECUTABLE"
    OVERLOADED_METHODS = "OVERLOADED_METHODS"
    LANGUAGE_MISMATCH = "LANGUAGE_MISMATCH"
    RUNTIME_ERROR = "RUNTIME_ERROR"

    __str__ = str.__str__


ErrorCauseInstrumentationConfigurationStatusReportOrStr: TypeAlias = Annotated[
    ErrorCauseInstrumentationConfigurationStatusReport | str,
    open_enum_validator(ErrorCauseInstrumentationConfigurationStatusReport),
]
