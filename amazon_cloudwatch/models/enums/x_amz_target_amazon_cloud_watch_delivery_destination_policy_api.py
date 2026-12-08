from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonCloudWatchDeliveryDestinationPolicyApi(str, Enum):
    LOGS_20140328_DELETE_DELIVERY_DESTINATION_POLICY = "Logs_20140328.DeleteDeliveryDestinationPolicy"

    __str__ = str.__str__


XAmzTargetAmazonCloudWatchDeliveryDestinationPolicyApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonCloudWatchDeliveryDestinationPolicyApi | str,
    open_enum_validator(XAmzTargetAmazonCloudWatchDeliveryDestinationPolicyApi),
]
