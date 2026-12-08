from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeAlarms(str, Enum):
    GRANITE_SERVICE_VERSION20100801_DESCRIBE_ALARMS = "GraniteServiceVersion20100801.DescribeAlarms"

    __str__ = str.__str__


XAmzTargetDescribeAlarmsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeAlarms | str, open_enum_validator(XAmzTargetDescribeAlarms)
]
