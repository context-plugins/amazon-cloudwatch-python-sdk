from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetLookupTable(str, Enum):
    LOGS_20140328_GET_LOOKUP_TABLE = "Logs_20140328.GetLookupTable"

    __str__ = str.__str__


XAmzTargetGetLookupTableOrStr: TypeAlias = Annotated[
    XAmzTargetGetLookupTable | str, open_enum_validator(XAmzTargetGetLookupTable)
]
