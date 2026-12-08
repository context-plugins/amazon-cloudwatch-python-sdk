from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteRetentionPolicy(str, Enum):
    LOGS_20140328_DELETE_RETENTION_POLICY = "Logs_20140328.DeleteRetentionPolicy"

    __str__ = str.__str__


XAmzTargetDeleteRetentionPolicyOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteRetentionPolicy | str, open_enum_validator(XAmzTargetDeleteRetentionPolicy)
]
