from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateLookupTable(str, Enum):
    LOGS_20140328_UPDATE_LOOKUP_TABLE = "Logs_20140328.UpdateLookupTable"

    __str__ = str.__str__


XAmzTargetUpdateLookupTableOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateLookupTable | str, open_enum_validator(XAmzTargetUpdateLookupTable)
]
