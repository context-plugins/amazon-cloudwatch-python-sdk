from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IndexCategory(str, Enum):
    DEFAULT = "DEFAULT"
    CUSTOM = "CUSTOM"
    AUTO = "AUTO"
    INACTIVE = "INACTIVE"

    __str__ = str.__str__


IndexCategoryOrStr: TypeAlias = Annotated[IndexCategory | str, open_enum_validator(IndexCategory)]
