from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateValue(str, Enum):
    """The state value for the alarm."""

    OK = "OK"
    ALARM = "ALARM"
    INSUFFICIENT_DATA = "INSUFFICIENT_DATA"

    __str__ = str.__str__


StateValueOrStr: TypeAlias = Annotated[StateValue | str, open_enum_validator(StateValue)]
