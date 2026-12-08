from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetTagResource(str, Enum):
    GRANITE_SERVICE_VERSION20100801_TAG_RESOURCE = "GraniteServiceVersion20100801.TagResource"

    __str__ = str.__str__


XAmzTargetTagResourceOrStr: TypeAlias = Annotated[
    XAmzTargetTagResource | str, open_enum_validator(XAmzTargetTagResource)
]
