from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OsType(str, Enum):
    """The operating system of the component."""

    WINDOWS = "WINDOWS"
    LINUX = "LINUX"

    __str__ = str.__str__


OsTypeOrStr: TypeAlias = Annotated[OsType | str, open_enum_validator(OsType)]
