from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ScheduleTypeUpdateScheduledQueryResponse(str, Enum):
    """The schedule type of the updated scheduled query."""

    CUSTOMER_MANAGED = "CUSTOMER_MANAGED"
    AWS_MANAGED = "AWS_MANAGED"

    __str__ = str.__str__


ScheduleTypeUpdateScheduledQueryResponseOrStr: TypeAlias = Annotated[
    ScheduleTypeUpdateScheduledQueryResponse | str, open_enum_validator(ScheduleTypeUpdateScheduledQueryResponse)
]
