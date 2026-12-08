from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CloudWatchEventSource(str, Enum):
    """The source of the CloudWatch Event."""

    EC2 = "EC2"
    CODE_DEPLOY = "CODE_DEPLOY"
    HEALTH = "HEALTH"
    RDS = "RDS"

    __str__ = str.__str__


CloudWatchEventSourceOrStr: TypeAlias = Annotated[
    CloudWatchEventSource | str, open_enum_validator(CloudWatchEventSource)
]
