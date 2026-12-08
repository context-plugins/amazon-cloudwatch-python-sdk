from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonCloudWatchDeliveryApi(str, Enum):
    LOGS_20140328_CREATE_DELIVERY = "Logs_20140328.CreateDelivery"

    __str__ = str.__str__


XAmzTargetAmazonCloudWatchDeliveryApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonCloudWatchDeliveryApi | str, open_enum_validator(XAmzTargetAmazonCloudWatchDeliveryApi)
]
