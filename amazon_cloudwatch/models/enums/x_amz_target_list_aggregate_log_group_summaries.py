from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListAggregateLogGroupSummaries(str, Enum):
    LOGS_20140328_LIST_AGGREGATE_LOG_GROUP_SUMMARIES = "Logs_20140328.ListAggregateLogGroupSummaries"

    __str__ = str.__str__


XAmzTargetListAggregateLogGroupSummariesOrStr: TypeAlias = Annotated[
    XAmzTargetListAggregateLogGroupSummaries | str, open_enum_validator(XAmzTargetListAggregateLogGroupSummaries)
]
