from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DistributionPutSubscriptionFilterRequest(str, Enum):
    """The method used to distribute log data to the destination. By default, log data is grouped by log stream, but the
    grouping can be set to random for a more even distribution. This property is only applicable when the destination is
    an Amazon Kinesis data stream."""

    RANDOM = "Random"
    BY_LOG_STREAM = "ByLogStream"

    __str__ = str.__str__


DistributionPutSubscriptionFilterRequestOrStr: TypeAlias = Annotated[
    DistributionPutSubscriptionFilterRequest | str, open_enum_validator(DistributionPutSubscriptionFilterRequest)
]
