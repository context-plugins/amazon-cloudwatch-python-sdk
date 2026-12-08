from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InstrumentationTypeCreateInstrumentationConfigurationResponse(str, Enum):
    """The type of instrumentation that was created, echoed from the request."""

    BREAKPOINT = "BREAKPOINT"
    PROBE = "PROBE"

    __str__ = str.__str__


InstrumentationTypeCreateInstrumentationConfigurationResponseOrStr: TypeAlias = Annotated[
    InstrumentationTypeCreateInstrumentationConfigurationResponse | str,
    open_enum_validator(InstrumentationTypeCreateInstrumentationConfigurationResponse),
]
