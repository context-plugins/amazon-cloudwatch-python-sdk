from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetScheduledQuery(str, Enum):
    LOGS_20140328_GET_SCHEDULED_QUERY = "Logs_20140328.GetScheduledQuery"

    __str__ = str.__str__


XAmzTargetGetScheduledQueryOrStr: TypeAlias = Annotated[
    XAmzTargetGetScheduledQuery | str, open_enum_validator(XAmzTargetGetScheduledQuery)
]
