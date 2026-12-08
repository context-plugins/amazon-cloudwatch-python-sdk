from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeDeliveryDestinations(str, Enum):
    LOGS_20140328_DESCRIBE_DELIVERY_DESTINATIONS = "Logs_20140328.DescribeDeliveryDestinations"

    __str__ = str.__str__


XAmzTargetDescribeDeliveryDestinationsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeDeliveryDestinations | str, open_enum_validator(XAmzTargetDescribeDeliveryDestinations)
]
