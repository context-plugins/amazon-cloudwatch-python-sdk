from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutResourcePolicy(str, Enum):
    LOGS_20140328_PUT_RESOURCE_POLICY = "Logs_20140328.PutResourcePolicy"

    __str__ = str.__str__


XAmzTargetPutResourcePolicyOrStr: TypeAlias = Annotated[
    XAmzTargetPutResourcePolicy | str, open_enum_validator(XAmzTargetPutResourcePolicy)
]
