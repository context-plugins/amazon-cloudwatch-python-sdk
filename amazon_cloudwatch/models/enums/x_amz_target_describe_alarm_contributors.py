from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeAlarmContributors(str, Enum):
    GRANITE_SERVICE_VERSION20100801_DESCRIBE_ALARM_CONTRIBUTORS = "GraniteServiceVersion20100801.DescribeAlarmContributors"

    __str__ = str.__str__


XAmzTargetDescribeAlarmContributorsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeAlarmContributors | str, open_enum_validator(XAmzTargetDescribeAlarmContributors)
]
