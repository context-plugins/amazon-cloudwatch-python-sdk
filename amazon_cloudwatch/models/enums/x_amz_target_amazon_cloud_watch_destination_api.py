from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonCloudWatchDestinationApi(str, Enum):
    LOGS_20140328_DELETE_DESTINATION = "Logs_20140328.DeleteDestination"

    __str__ = str.__str__


XAmzTargetAmazonCloudWatchDestinationApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonCloudWatchDestinationApi | str, open_enum_validator(XAmzTargetAmazonCloudWatchDestinationApi)
]
