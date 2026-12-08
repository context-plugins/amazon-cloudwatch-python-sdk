from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonCloudWatchDeliveryDestinationApi(str, Enum):
    LOGS_20140328_DELETE_DELIVERY_DESTINATION = "Logs_20140328.DeleteDeliveryDestination"

    __str__ = str.__str__


XAmzTargetAmazonCloudWatchDeliveryDestinationApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonCloudWatchDeliveryDestinationApi | str,
    open_enum_validator(XAmzTargetAmazonCloudWatchDeliveryDestinationApi),
]
