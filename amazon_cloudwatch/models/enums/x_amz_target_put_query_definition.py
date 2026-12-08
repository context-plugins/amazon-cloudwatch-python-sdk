from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutQueryDefinition(str, Enum):
    LOGS_20140328_PUT_QUERY_DEFINITION = "Logs_20140328.PutQueryDefinition"

    __str__ = str.__str__


XAmzTargetPutQueryDefinitionOrStr: TypeAlias = Annotated[
    XAmzTargetPutQueryDefinition | str, open_enum_validator(XAmzTargetPutQueryDefinition)
]
