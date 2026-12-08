from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EventResourceType(str, Enum):
    """The resource type that Application Insights attempted to configure, for example, CLOUDWATCH_ALARM."""

    CLOUDWATCH_ALARM = "CLOUDWATCH_ALARM"
    CLOUDWATCH_LOG = "CLOUDWATCH_LOG"
    CLOUDFORMATION = "CLOUDFORMATION"
    SSM_ASSOCIATION = "SSM_ASSOCIATION"

    __str__ = str.__str__


EventResourceTypeOrStr: TypeAlias = Annotated[EventResourceType | str, open_enum_validator(EventResourceType)]
