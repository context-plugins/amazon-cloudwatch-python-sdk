from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Language(str, Enum):
    """The programming language for this instrumentation point, such as Java, Python, or JavaScript."""

    JAVA = "Java"
    PYTHON = "Python"
    JAVASCRIPT = "Javascript"

    __str__ = str.__str__


LanguageOrStr: TypeAlias = Annotated[Language | str, open_enum_validator(Language)]
