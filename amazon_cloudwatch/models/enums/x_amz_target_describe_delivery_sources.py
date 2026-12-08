from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeDeliverySources(str, Enum):
    LOGS_20140328_DESCRIBE_DELIVERY_SOURCES = "Logs_20140328.DescribeDeliverySources"

    __str__ = str.__str__


XAmzTargetDescribeDeliverySourcesOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeDeliverySources | str, open_enum_validator(XAmzTargetDescribeDeliverySources)
]
