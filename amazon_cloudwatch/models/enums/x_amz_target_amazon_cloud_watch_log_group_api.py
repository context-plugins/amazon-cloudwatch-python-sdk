from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonCloudWatchLogGroupApi(str, Enum):
    LOGS_20140328_CREATE_LOG_GROUP = "Logs_20140328.CreateLogGroup"

    __str__ = str.__str__


XAmzTargetAmazonCloudWatchLogGroupApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonCloudWatchLogGroupApi | str, open_enum_validator(XAmzTargetAmazonCloudWatchLogGroupApi)
]
