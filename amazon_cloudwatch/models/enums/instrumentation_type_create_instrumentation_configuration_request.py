from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InstrumentationTypeCreateInstrumentationConfigurationRequest(str, Enum):
    """Type of instrumentation: BREAKPOINT (temporary) or PROBE (permanent)"""

    BREAKPOINT = "BREAKPOINT"
    PROBE = "PROBE"

    __str__ = str.__str__


InstrumentationTypeCreateInstrumentationConfigurationRequestOrStr: TypeAlias = Annotated[
    InstrumentationTypeCreateInstrumentationConfigurationRequest | str,
    open_enum_validator(InstrumentationTypeCreateInstrumentationConfigurationRequest),
]
