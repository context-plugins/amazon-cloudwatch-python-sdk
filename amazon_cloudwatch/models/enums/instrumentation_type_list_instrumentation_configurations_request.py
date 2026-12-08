from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InstrumentationTypeListInstrumentationConfigurationsRequest(str, Enum):
    """Type of instrumentation configuration (BREAKPOINT or PROBE). Required to determine which backing store to
    query."""

    BREAKPOINT = "BREAKPOINT"
    PROBE = "PROBE"

    __str__ = str.__str__


InstrumentationTypeListInstrumentationConfigurationsRequestOrStr: TypeAlias = Annotated[
    InstrumentationTypeListInstrumentationConfigurationsRequest | str,
    open_enum_validator(InstrumentationTypeListInstrumentationConfigurationsRequest),
]
