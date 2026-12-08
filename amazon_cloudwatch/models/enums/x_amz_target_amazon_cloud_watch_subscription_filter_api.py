from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonCloudWatchSubscriptionFilterApi(str, Enum):
    LOGS_20140328_DELETE_SUBSCRIPTION_FILTER = "Logs_20140328.DeleteSubscriptionFilter"

    __str__ = str.__str__


XAmzTargetAmazonCloudWatchSubscriptionFilterApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonCloudWatchSubscriptionFilterApi | str,
    open_enum_validator(XAmzTargetAmazonCloudWatchSubscriptionFilterApi),
]
