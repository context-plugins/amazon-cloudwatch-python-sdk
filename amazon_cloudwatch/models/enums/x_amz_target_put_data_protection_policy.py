from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutDataProtectionPolicy(str, Enum):
    LOGS_20140328_PUT_DATA_PROTECTION_POLICY = "Logs_20140328.PutDataProtectionPolicy"

    __str__ = str.__str__


XAmzTargetPutDataProtectionPolicyOrStr: TypeAlias = Annotated[
    XAmzTargetPutDataProtectionPolicy | str, open_enum_validator(XAmzTargetPutDataProtectionPolicy)
]
