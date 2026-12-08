from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonCloudWatchScheduledQueryApi(str, Enum):
    LOGS_20140328_CREATE_SCHEDULED_QUERY = "Logs_20140328.CreateScheduledQuery"

    __str__ = str.__str__


XAmzTargetAmazonCloudWatchScheduledQueryApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonCloudWatchScheduledQueryApi | str, open_enum_validator(XAmzTargetAmazonCloudWatchScheduledQueryApi)
]
