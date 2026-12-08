from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeLogGroups(str, Enum):
    LOGS_20140328_DESCRIBE_LOG_GROUPS = "Logs_20140328.DescribeLogGroups"

    __str__ = str.__str__


XAmzTargetDescribeLogGroupsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeLogGroups | str, open_enum_validator(XAmzTargetDescribeLogGroups)
]
