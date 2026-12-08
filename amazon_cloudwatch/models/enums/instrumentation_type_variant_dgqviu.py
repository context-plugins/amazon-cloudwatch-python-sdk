from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InstrumentationTypeVariantDgqviu(str, Enum):
    """Type of instrumentation configuration (BREAKPOINT or PROBE). Required to identify the configuration to
    retrieve."""

    BREAKPOINT = "BREAKPOINT"
    PROBE = "PROBE"

    __str__ = str.__str__


InstrumentationTypeVariantDgqviuOrStr: TypeAlias = Annotated[
    InstrumentationTypeVariantDgqviu | str, open_enum_validator(InstrumentationTypeVariantDgqviu)
]
