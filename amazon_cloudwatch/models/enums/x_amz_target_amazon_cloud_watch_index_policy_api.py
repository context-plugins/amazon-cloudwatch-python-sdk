from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonCloudWatchIndexPolicyApi(str, Enum):
    LOGS_20140328_DELETE_INDEX_POLICY = "Logs_20140328.DeleteIndexPolicy"

    __str__ = str.__str__


XAmzTargetAmazonCloudWatchIndexPolicyApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonCloudWatchIndexPolicyApi | str, open_enum_validator(XAmzTargetAmazonCloudWatchIndexPolicyApi)
]
