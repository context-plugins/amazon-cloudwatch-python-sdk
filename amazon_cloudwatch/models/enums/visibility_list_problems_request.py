from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class VisibilityListProblemsRequest(str, Enum):
    """Specifies whether or not you can view the problem. If not specified, visible and ignored problems are
    returned."""

    IGNORED = "IGNORED"
    VISIBLE = "VISIBLE"

    __str__ = str.__str__


VisibilityListProblemsRequestOrStr: TypeAlias = Annotated[
    VisibilityListProblemsRequest | str, open_enum_validator(VisibilityListProblemsRequest)
]
