from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonCloudWatchOperationsApi(str, Enum):
    LOGS_20140328_FILTER_LOG_EVENTS = "Logs_20140328.FilterLogEvents"

    __str__ = str.__str__


XAmzTargetAmazonCloudWatchOperationsApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonCloudWatchOperationsApi | str, open_enum_validator(XAmzTargetAmazonCloudWatchOperationsApi)
]
