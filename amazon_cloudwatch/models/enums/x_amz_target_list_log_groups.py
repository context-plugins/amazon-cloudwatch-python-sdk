from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListLogGroups(str, Enum):
    LOGS_20140328_LIST_LOG_GROUPS = "Logs_20140328.ListLogGroups"

    __str__ = str.__str__


XAmzTargetListLogGroupsOrStr: TypeAlias = Annotated[
    XAmzTargetListLogGroups | str, open_enum_validator(XAmzTargetListLogGroups)
]
