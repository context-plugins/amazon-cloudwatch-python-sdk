from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetDataProtectionPolicy(str, Enum):
    LOGS_20140328_GET_DATA_PROTECTION_POLICY = "Logs_20140328.GetDataProtectionPolicy"

    __str__ = str.__str__


XAmzTargetGetDataProtectionPolicyOrStr: TypeAlias = Annotated[
    XAmzTargetGetDataProtectionPolicy | str, open_enum_validator(XAmzTargetGetDataProtectionPolicy)
]
