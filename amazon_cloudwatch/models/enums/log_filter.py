from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LogFilter(str, Enum):
    """The log filter of the observation."""

    ERROR = "ERROR"
    WARN = "WARN"
    INFO = "INFO"

    __str__ = str.__str__


LogFilterOrStr: TypeAlias = Annotated[LogFilter | str, open_enum_validator(LogFilter)]
