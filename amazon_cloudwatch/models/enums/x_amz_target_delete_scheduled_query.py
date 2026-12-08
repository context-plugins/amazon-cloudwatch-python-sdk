from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteScheduledQuery(str, Enum):
    LOGS_20140328_DELETE_SCHEDULED_QUERY = "Logs_20140328.DeleteScheduledQuery"

    __str__ = str.__str__


XAmzTargetDeleteScheduledQueryOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteScheduledQuery | str, open_enum_validator(XAmzTargetDeleteScheduledQuery)
]
