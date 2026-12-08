from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonCloudWatchSourceApi(str, Enum):
    LOGS_20140328_ASSOCIATE_SOURCE_TO_S3_TABLE_INTEGRATION = "Logs_20140328.AssociateSourceToS3TableIntegration"

    __str__ = str.__str__


XAmzTargetAmazonCloudWatchSourceApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonCloudWatchSourceApi | str, open_enum_validator(XAmzTargetAmazonCloudWatchSourceApi)
]
