from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutDeliveryDestination(str, Enum):
    LOGS_20140328_PUT_DELIVERY_DESTINATION = "Logs_20140328.PutDeliveryDestination"

    __str__ = str.__str__


XAmzTargetPutDeliveryDestinationOrStr: TypeAlias = Annotated[
    XAmzTargetPutDeliveryDestination | str, open_enum_validator(XAmzTargetPutDeliveryDestination)
]
