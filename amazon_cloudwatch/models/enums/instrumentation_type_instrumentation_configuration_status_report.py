from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InstrumentationTypeInstrumentationConfigurationStatusReport(str, Enum):
    """The type of instrumentation configuration being reported."""

    BREAKPOINT = "BREAKPOINT"
    PROBE = "PROBE"

    __str__ = str.__str__


InstrumentationTypeInstrumentationConfigurationStatusReportOrStr: TypeAlias = Annotated[
    InstrumentationTypeInstrumentationConfigurationStatusReport | str,
    open_enum_validator(InstrumentationTypeInstrumentationConfigurationStatusReport),
]
