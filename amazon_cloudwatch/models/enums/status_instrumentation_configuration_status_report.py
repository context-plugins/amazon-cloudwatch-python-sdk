from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusInstrumentationConfigurationStatusReport(str, Enum):
    """The status of the instrumentation configuration: READY, ERROR, ACTIVE, or DISABLED."""

    READY = "READY"
    ERROR = "ERROR"
    ACTIVE = "ACTIVE"
    DISABLED = "DISABLED"

    __str__ = str.__str__


StatusInstrumentationConfigurationStatusReportOrStr: TypeAlias = Annotated[
    StatusInstrumentationConfigurationStatusReport | str,
    open_enum_validator(StatusInstrumentationConfigurationStatusReport),
]
