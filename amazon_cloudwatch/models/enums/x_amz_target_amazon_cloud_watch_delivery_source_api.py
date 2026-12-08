from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonCloudWatchDeliverySourceApi(str, Enum):
    LOGS_20140328_DELETE_DELIVERY_SOURCE = "Logs_20140328.DeleteDeliverySource"

    __str__ = str.__str__


XAmzTargetAmazonCloudWatchDeliverySourceApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonCloudWatchDeliverySourceApi | str, open_enum_validator(XAmzTargetAmazonCloudWatchDeliverySourceApi)
]
