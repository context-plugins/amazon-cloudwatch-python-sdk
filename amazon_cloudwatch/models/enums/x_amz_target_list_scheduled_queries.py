from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListScheduledQueries(str, Enum):
    LOGS_20140328_LIST_SCHEDULED_QUERIES = "Logs_20140328.ListScheduledQueries"

    __str__ = str.__str__


XAmzTargetListScheduledQueriesOrStr: TypeAlias = Annotated[
    XAmzTargetListScheduledQueries | str, open_enum_validator(XAmzTargetListScheduledQueries)
]
