from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetTransformer(str, Enum):
    LOGS_20140328_GET_TRANSFORMER = "Logs_20140328.GetTransformer"

    __str__ = str.__str__


XAmzTargetGetTransformerOrStr: TypeAlias = Annotated[
    XAmzTargetGetTransformer | str, open_enum_validator(XAmzTargetGetTransformer)
]
