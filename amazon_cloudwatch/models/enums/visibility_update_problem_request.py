from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class VisibilityUpdateProblemRequest(str, Enum):
    """The visibility of a problem. When you pass a value of IGNORED, the problem is removed from the default view, and
    all notifications for the problem are suspended. When VISIBLE is passed, the IGNORED action is reversed."""

    IGNORED = "IGNORED"
    VISIBLE = "VISIBLE"

    __str__ = str.__str__


VisibilityUpdateProblemRequestOrStr: TypeAlias = Annotated[
    VisibilityUpdateProblemRequest | str, open_enum_validator(VisibilityUpdateProblemRequest)
]
