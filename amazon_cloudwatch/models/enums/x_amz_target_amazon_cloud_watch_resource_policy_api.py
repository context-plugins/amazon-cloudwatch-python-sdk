from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonCloudWatchResourcePolicyApi(str, Enum):
    LOGS_20140328_DELETE_RESOURCE_POLICY = "Logs_20140328.DeleteResourcePolicy"

    __str__ = str.__str__


XAmzTargetAmazonCloudWatchResourcePolicyApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonCloudWatchResourcePolicyApi | str, open_enum_validator(XAmzTargetAmazonCloudWatchResourcePolicyApi)
]
