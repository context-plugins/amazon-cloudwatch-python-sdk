from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ScheduleType(str, Enum):
    """The schedule type of the scheduled query. Valid values are CUSTOMER_MANAGED and AWS_MANAGED."""

    CUSTOMER_MANAGED = "CUSTOMER_MANAGED"
    AWS_MANAGED = "AWS_MANAGED"

    __str__ = str.__str__


ScheduleTypeOrStr: TypeAlias = Annotated[ScheduleType | str, open_enum_validator(ScheduleType)]
