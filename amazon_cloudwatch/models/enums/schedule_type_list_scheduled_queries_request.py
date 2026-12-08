from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ScheduleTypeListScheduledQueriesRequest(str, Enum):
    """Filter scheduled queries by schedule type. Valid values are CUSTOMER_MANAGED and AWS_MANAGED. If not specified,
    scheduled queries of all schedule types are returned."""

    CUSTOMER_MANAGED = "CUSTOMER_MANAGED"
    AWS_MANAGED = "AWS_MANAGED"

    __str__ = str.__str__


ScheduleTypeListScheduledQueriesRequestOrStr: TypeAlias = Annotated[
    ScheduleTypeListScheduledQueriesRequest | str, open_enum_validator(ScheduleTypeListScheduledQueriesRequest)
]
