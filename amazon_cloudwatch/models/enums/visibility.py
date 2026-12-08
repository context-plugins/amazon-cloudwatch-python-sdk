from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Visibility(str, Enum):
    """Specifies whether or not you can view the problem. Updates to ignored problems do not generate notifications."""

    IGNORED = "IGNORED"
    VISIBLE = "VISIBLE"

    __str__ = str.__str__


VisibilityOrStr: TypeAlias = Annotated[Visibility | str, open_enum_validator(Visibility)]
