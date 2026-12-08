from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutDestinationPolicy(str, Enum):
    LOGS_20140328_PUT_DESTINATION_POLICY = "Logs_20140328.PutDestinationPolicy"

    __str__ = str.__str__


XAmzTargetPutDestinationPolicyOrStr: TypeAlias = Annotated[
    XAmzTargetPutDestinationPolicy | str, open_enum_validator(XAmzTargetPutDestinationPolicy)
]
