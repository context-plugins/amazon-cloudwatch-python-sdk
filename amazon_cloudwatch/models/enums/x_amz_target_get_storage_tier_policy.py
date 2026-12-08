from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetStorageTierPolicy(str, Enum):
    LOGS_20140328_GET_STORAGE_TIER_POLICY = "Logs_20140328.GetStorageTierPolicy"

    __str__ = str.__str__


XAmzTargetGetStorageTierPolicyOrStr: TypeAlias = Annotated[
    XAmzTargetGetStorageTierPolicy | str, open_enum_validator(XAmzTargetGetStorageTierPolicy)
]
