from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutDeliveryDestinationPolicy(str, Enum):
    LOGS_20140328_PUT_DELIVERY_DESTINATION_POLICY = "Logs_20140328.PutDeliveryDestinationPolicy"

    __str__ = str.__str__


XAmzTargetPutDeliveryDestinationPolicyOrStr: TypeAlias = Annotated[
    XAmzTargetPutDeliveryDestinationPolicy | str, open_enum_validator(XAmzTargetPutDeliveryDestinationPolicy)
]
