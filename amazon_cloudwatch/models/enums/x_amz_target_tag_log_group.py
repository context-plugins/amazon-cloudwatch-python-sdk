from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetTagLogGroup(str, Enum):
    LOGS_20140328_TAG_LOG_GROUP = "Logs_20140328.TagLogGroup"

    __str__ = str.__str__


XAmzTargetTagLogGroupOrStr: TypeAlias = Annotated[
    XAmzTargetTagLogGroup | str, open_enum_validator(XAmzTargetTagLogGroup)
]
