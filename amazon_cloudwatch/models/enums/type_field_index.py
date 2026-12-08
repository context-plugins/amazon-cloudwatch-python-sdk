from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeFieldIndex(str, Enum):
    """The type of index. Specify FACET for facet-based indexing or FIELD_INDEX for field-based indexing. This
    determines how the field is indexed and can be queried."""

    FACET = "FACET"
    FIELD_INDEX = "FIELD_INDEX"

    __str__ = str.__str__


TypeFieldIndexOrStr: TypeAlias = Annotated[TypeFieldIndex | str, open_enum_validator(TypeFieldIndex)]
