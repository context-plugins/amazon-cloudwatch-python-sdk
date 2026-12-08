from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutStorageTierPolicy(str, Enum):
    LOGS_20140328_PUT_STORAGE_TIER_POLICY = "Logs_20140328.PutStorageTierPolicy"

    __str__ = str.__str__


XAmzTargetPutStorageTierPolicyOrStr: TypeAlias = Annotated[
    XAmzTargetPutStorageTierPolicy | str, open_enum_validator(XAmzTargetPutStorageTierPolicy)
]
