from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutDestination(str, Enum):
    LOGS_20140328_PUT_DESTINATION = "Logs_20140328.PutDestination"

    __str__ = str.__str__


XAmzTargetPutDestinationOrStr: TypeAlias = Annotated[
    XAmzTargetPutDestination | str, open_enum_validator(XAmzTargetPutDestination)
]
