from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutLogGroupDeletionProtection(str, Enum):
    LOGS_20140328_PUT_LOG_GROUP_DELETION_PROTECTION = "Logs_20140328.PutLogGroupDeletionProtection"

    __str__ = str.__str__


XAmzTargetPutLogGroupDeletionProtectionOrStr: TypeAlias = Annotated[
    XAmzTargetPutLogGroupDeletionProtection | str, open_enum_validator(XAmzTargetPutLogGroupDeletionProtection)
]
