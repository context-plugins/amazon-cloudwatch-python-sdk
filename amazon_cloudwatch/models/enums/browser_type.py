from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BrowserType(str, Enum):
    """The browser type associated with this browser configuration."""

    CHROME = "CHROME"
    FIREFOX = "FIREFOX"

    __str__ = str.__str__


BrowserTypeOrStr: TypeAlias = Annotated[BrowserType | str, open_enum_validator(BrowserType)]
