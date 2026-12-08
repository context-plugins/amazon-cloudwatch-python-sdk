from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUntagLogGroup(str, Enum):
    LOGS_20140328_UNTAG_LOG_GROUP = "Logs_20140328.UntagLogGroup"

    __str__ = str.__str__


XAmzTargetUntagLogGroupOrStr: TypeAlias = Annotated[
    XAmzTargetUntagLogGroup | str, open_enum_validator(XAmzTargetUntagLogGroup)
]
