from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListLogGroupsForQuery(str, Enum):
    LOGS_20140328_LIST_LOG_GROUPS_FOR_QUERY = "Logs_20140328.ListLogGroupsForQuery"

    __str__ = str.__str__


XAmzTargetListLogGroupsForQueryOrStr: TypeAlias = Annotated[
    XAmzTargetListLogGroupsForQuery | str, open_enum_validator(XAmzTargetListLogGroupsForQuery)
]
