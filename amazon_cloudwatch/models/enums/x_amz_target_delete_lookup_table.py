from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteLookupTable(str, Enum):
    LOGS_20140328_DELETE_LOOKUP_TABLE = "Logs_20140328.DeleteLookupTable"

    __str__ = str.__str__


XAmzTargetDeleteLookupTableOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteLookupTable | str, open_enum_validator(XAmzTargetDeleteLookupTable)
]
