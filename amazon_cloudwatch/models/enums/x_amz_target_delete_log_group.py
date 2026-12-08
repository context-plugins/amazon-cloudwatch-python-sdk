from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteLogGroup(str, Enum):
    LOGS_20140328_DELETE_LOG_GROUP = "Logs_20140328.DeleteLogGroup"

    __str__ = str.__str__


XAmzTargetDeleteLogGroupOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteLogGroup | str, open_enum_validator(XAmzTargetDeleteLogGroup)
]
