from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateValueAmazonCloudWatchAmazonCloudwatchApiApi(str, Enum):
    """The value of the state."""

    OK = "OK"
    ALARM = "ALARM"
    INSUFFICIENT_DATA = "INSUFFICIENT_DATA"

    __str__ = str.__str__


StateValueAmazonCloudWatchAmazonCloudwatchApiApiOrStr: TypeAlias = Annotated[
    StateValueAmazonCloudWatchAmazonCloudwatchApiApi | str,
    open_enum_validator(StateValueAmazonCloudWatchAmazonCloudwatchApiApi),
]
