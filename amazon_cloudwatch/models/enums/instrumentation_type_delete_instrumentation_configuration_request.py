from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InstrumentationTypeDeleteInstrumentationConfigurationRequest(str, Enum):
    """Type of instrumentation configuration (BREAKPOINT or PROBE). Required to identify the configuration to delete."""

    BREAKPOINT = "BREAKPOINT"
    PROBE = "PROBE"

    __str__ = str.__str__


InstrumentationTypeDeleteInstrumentationConfigurationRequestOrStr: TypeAlias = Annotated[
    InstrumentationTypeDeleteInstrumentationConfigurationRequest | str,
    open_enum_validator(InstrumentationTypeDeleteInstrumentationConfigurationRequest),
]
