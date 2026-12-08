from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateVariantCuirjm(str, Enum):
    """The current state of the scheduled query."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


StateVariantCuirjmOrStr: TypeAlias = Annotated[StateVariantCuirjm | str, open_enum_validator(StateVariantCuirjm)]
