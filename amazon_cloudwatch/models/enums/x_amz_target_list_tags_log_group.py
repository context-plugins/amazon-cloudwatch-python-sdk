from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListTagsLogGroup(str, Enum):
    LOGS_20140328_LIST_TAGS_LOG_GROUP = "Logs_20140328.ListTagsLogGroup"

    __str__ = str.__str__


XAmzTargetListTagsLogGroupOrStr: TypeAlias = Annotated[
    XAmzTargetListTagsLogGroup | str, open_enum_validator(XAmzTargetListTagsLogGroup)
]
