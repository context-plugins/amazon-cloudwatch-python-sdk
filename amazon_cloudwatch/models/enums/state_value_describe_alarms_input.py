from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateValueDescribeAlarmsInput(str, Enum):
    """Specify this parameter to receive information only about alarms that are currently in the state that you
    specify."""

    OK = "OK"
    ALARM = "ALARM"
    INSUFFICIENT_DATA = "INSUFFICIENT_DATA"

    __str__ = str.__str__


StateValueDescribeAlarmsInputOrStr: TypeAlias = Annotated[
    StateValueDescribeAlarmsInput | str, open_enum_validator(StateValueDescribeAlarmsInput)
]
