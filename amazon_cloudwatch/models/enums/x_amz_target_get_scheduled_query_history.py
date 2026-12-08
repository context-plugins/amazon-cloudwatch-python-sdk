from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetScheduledQueryHistory(str, Enum):
    LOGS_20140328_GET_SCHEDULED_QUERY_HISTORY = "Logs_20140328.GetScheduledQueryHistory"

    __str__ = str.__str__


XAmzTargetGetScheduledQueryHistoryOrStr: TypeAlias = Annotated[
    XAmzTargetGetScheduledQueryHistory | str, open_enum_validator(XAmzTargetGetScheduledQueryHistory)
]
