from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonCloudWatchLookupTableApi(str, Enum):
    LOGS_20140328_CREATE_LOOKUP_TABLE = "Logs_20140328.CreateLookupTable"

    __str__ = str.__str__


XAmzTargetAmazonCloudWatchLookupTableApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonCloudWatchLookupTableApi | str, open_enum_validator(XAmzTargetAmazonCloudWatchLookupTableApi)
]
