from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetDeliveryDestinationPolicy(str, Enum):
    LOGS_20140328_GET_DELIVERY_DESTINATION_POLICY = "Logs_20140328.GetDeliveryDestinationPolicy"

    __str__ = str.__str__


XAmzTargetGetDeliveryDestinationPolicyOrStr: TypeAlias = Annotated[
    XAmzTargetGetDeliveryDestinationPolicy | str, open_enum_validator(XAmzTargetGetDeliveryDestinationPolicy)
]
