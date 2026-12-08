from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonCloudWatchQueryApi(str, Enum):
    LOGS_20140328_DESCRIBE_QUERIES = "Logs_20140328.DescribeQueries"

    __str__ = str.__str__


XAmzTargetAmazonCloudWatchQueryApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonCloudWatchQueryApi | str, open_enum_validator(XAmzTargetAmazonCloudWatchQueryApi)
]
