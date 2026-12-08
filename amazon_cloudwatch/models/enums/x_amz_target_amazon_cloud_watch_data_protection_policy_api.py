from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonCloudWatchDataProtectionPolicyApi(str, Enum):
    LOGS_20140328_DELETE_DATA_PROTECTION_POLICY = "Logs_20140328.DeleteDataProtectionPolicy"

    __str__ = str.__str__


XAmzTargetAmazonCloudWatchDataProtectionPolicyApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonCloudWatchDataProtectionPolicyApi | str,
    open_enum_validator(XAmzTargetAmazonCloudWatchDataProtectionPolicyApi),
]
