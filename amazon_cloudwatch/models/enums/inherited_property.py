from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InheritedProperty(str, Enum):
    ACCOUNT_DATA_PROTECTION = "ACCOUNT_DATA_PROTECTION"

    __str__ = str.__str__


InheritedPropertyOrStr: TypeAlias = Annotated[InheritedProperty | str, open_enum_validator(InheritedProperty)]
