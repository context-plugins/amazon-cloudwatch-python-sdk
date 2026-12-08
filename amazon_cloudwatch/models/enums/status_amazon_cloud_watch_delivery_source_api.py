from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonCloudWatchDeliverySourceApi(str, Enum):
    """The status of the delivery source. A delivery source can have the status ACTIVE or INACTIVE. Note: This value is
    defined for selective log types."""

    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"

    __str__ = str.__str__


StatusAmazonCloudWatchDeliverySourceApiOrStr: TypeAlias = Annotated[
    StatusAmazonCloudWatchDeliverySourceApi | str, open_enum_validator(StatusAmazonCloudWatchDeliverySourceApi)
]
