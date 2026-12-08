from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResolutionMethod(str, Enum):
    """Specifies how the problem was resolved. If the value is AUTOMATIC, the system resolved the problem. If the value
    is MANUAL, the user resolved the problem. If the value is UNRESOLVED, then the problem is not resolved."""

    MANUAL = "MANUAL"
    AUTOMATIC = "AUTOMATIC"
    UNRESOLVED = "UNRESOLVED"

    __str__ = str.__str__


ResolutionMethodOrStr: TypeAlias = Annotated[ResolutionMethod | str, open_enum_validator(ResolutionMethod)]
