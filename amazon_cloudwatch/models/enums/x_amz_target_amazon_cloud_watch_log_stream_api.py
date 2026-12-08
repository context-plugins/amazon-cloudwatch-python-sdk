from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonCloudWatchLogStreamApi(str, Enum):
    LOGS_20140328_CREATE_LOG_STREAM = "Logs_20140328.CreateLogStream"

    __str__ = str.__str__


XAmzTargetAmazonCloudWatchLogStreamApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonCloudWatchLogStreamApi | str, open_enum_validator(XAmzTargetAmazonCloudWatchLogStreamApi)
]
