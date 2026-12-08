from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InstrumentationType(str, Enum):
    """Instrumentation type: BREAKPOINT or PROBE."""

    BREAKPOINT = "BREAKPOINT"
    PROBE = "PROBE"

    __str__ = str.__str__


InstrumentationTypeOrStr: TypeAlias = Annotated[InstrumentationType | str, open_enum_validator(InstrumentationType)]
