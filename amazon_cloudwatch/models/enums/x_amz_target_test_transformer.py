from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetTestTransformer(str, Enum):
    LOGS_20140328_TEST_TRANSFORMER = "Logs_20140328.TestTransformer"

    __str__ = str.__str__


XAmzTargetTestTransformerOrStr: TypeAlias = Annotated[
    XAmzTargetTestTransformer | str, open_enum_validator(XAmzTargetTestTransformer)
]
