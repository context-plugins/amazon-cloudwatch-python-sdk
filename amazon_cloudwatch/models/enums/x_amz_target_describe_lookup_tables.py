from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeLookupTables(str, Enum):
    LOGS_20140328_DESCRIBE_LOOKUP_TABLES = "Logs_20140328.DescribeLookupTables"

    __str__ = str.__str__


XAmzTargetDescribeLookupTablesOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeLookupTables | str, open_enum_validator(XAmzTargetDescribeLookupTables)
]
