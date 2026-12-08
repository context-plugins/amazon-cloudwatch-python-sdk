from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InstrumentationTypeUnprocessedStatusEvent(str, Enum):
    """The type of instrumentation configuration for the unprocessed status event."""

    BREAKPOINT = "BREAKPOINT"
    PROBE = "PROBE"

    __str__ = str.__str__


InstrumentationTypeUnprocessedStatusEventOrStr: TypeAlias = Annotated[
    InstrumentationTypeUnprocessedStatusEvent | str, open_enum_validator(InstrumentationTypeUnprocessedStatusEvent)
]
