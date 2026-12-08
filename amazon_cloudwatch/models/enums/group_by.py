from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class GroupBy(str, Enum):
    """Specifies how to group the log groups in the summary."""

    DATA_SOURCE_NAME_TYPE_AND_FORMAT = "DATA_SOURCE_NAME_TYPE_AND_FORMAT"
    DATA_SOURCE_NAME_AND_TYPE = "DATA_SOURCE_NAME_AND_TYPE"

    __str__ = str.__str__


GroupByOrStr: TypeAlias = Annotated[GroupBy | str, open_enum_validator(GroupBy)]
