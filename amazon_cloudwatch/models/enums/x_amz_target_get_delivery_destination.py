from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetDeliveryDestination(str, Enum):
    LOGS_20140328_GET_DELIVERY_DESTINATION = "Logs_20140328.GetDeliveryDestination"

    __str__ = str.__str__


XAmzTargetGetDeliveryDestinationOrStr: TypeAlias = Annotated[
    XAmzTargetGetDeliveryDestination | str, open_enum_validator(XAmzTargetGetDeliveryDestination)
]
