from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutAccountPolicy(str, Enum):
    LOGS_20140328_PUT_ACCOUNT_POLICY = "Logs_20140328.PutAccountPolicy"

    __str__ = str.__str__


XAmzTargetPutAccountPolicyOrStr: TypeAlias = Annotated[
    XAmzTargetPutAccountPolicy | str, open_enum_validator(XAmzTargetPutAccountPolicy)
]
