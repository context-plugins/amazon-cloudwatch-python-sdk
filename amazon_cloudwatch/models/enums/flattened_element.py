from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FlattenedElement(str, Enum):
    """If you set flatten to true, use flattenedElement to specify which element, first or last, to keep. You must
    specify this parameter if flatten is true"""

    FIRST = "first"
    LAST = "last"

    __str__ = str.__str__


FlattenedElementOrStr: TypeAlias = Annotated[FlattenedElement | str, open_enum_validator(FlattenedElement)]
