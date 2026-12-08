from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutTransformer(str, Enum):
    LOGS_20140328_PUT_TRANSFORMER = "Logs_20140328.PutTransformer"

    __str__ = str.__str__


XAmzTargetPutTransformerOrStr: TypeAlias = Annotated[
    XAmzTargetPutTransformer | str, open_enum_validator(XAmzTargetPutTransformer)
]
