from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutRetentionPolicy(str, Enum):
    LOGS_20140328_PUT_RETENTION_POLICY = "Logs_20140328.PutRetentionPolicy"

    __str__ = str.__str__


XAmzTargetPutRetentionPolicyOrStr: TypeAlias = Annotated[
    XAmzTargetPutRetentionPolicy | str, open_enum_validator(XAmzTargetPutRetentionPolicy)
]
