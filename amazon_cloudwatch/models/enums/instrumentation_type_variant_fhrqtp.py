from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InstrumentationTypeVariantFhrqtp(str, Enum):
    """The type of instrumentation for this configuration."""

    BREAKPOINT = "BREAKPOINT"
    PROBE = "PROBE"

    __str__ = str.__str__


InstrumentationTypeVariantFhrqtpOrStr: TypeAlias = Annotated[
    InstrumentationTypeVariantFhrqtp | str, open_enum_validator(InstrumentationTypeVariantFhrqtp)
]
