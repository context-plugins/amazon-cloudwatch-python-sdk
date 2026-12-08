from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonCloudWatchTransformerApi(str, Enum):
    LOGS_20140328_DELETE_TRANSFORMER = "Logs_20140328.DeleteTransformer"

    __str__ = str.__str__


XAmzTargetAmazonCloudWatchTransformerApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonCloudWatchTransformerApi | str, open_enum_validator(XAmzTargetAmazonCloudWatchTransformerApi)
]
