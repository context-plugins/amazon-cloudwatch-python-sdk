from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeDeliveries(str, Enum):
    LOGS_20140328_DESCRIBE_DELIVERIES = "Logs_20140328.DescribeDeliveries"

    __str__ = str.__str__


XAmzTargetDescribeDeliveriesOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeDeliveries | str, open_enum_validator(XAmzTargetDescribeDeliveries)
]
