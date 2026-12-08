from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutIndexPolicy(str, Enum):
    LOGS_20140328_PUT_INDEX_POLICY = "Logs_20140328.PutIndexPolicy"

    __str__ = str.__str__


XAmzTargetPutIndexPolicyOrStr: TypeAlias = Annotated[
    XAmzTargetPutIndexPolicy | str, open_enum_validator(XAmzTargetPutIndexPolicy)
]
