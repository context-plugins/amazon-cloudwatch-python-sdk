from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BrowserTypeCanaryRun(str, Enum):
    """The browser type associated with this canary run."""

    CHROME = "CHROME"
    FIREFOX = "FIREFOX"

    __str__ = str.__str__


BrowserTypeCanaryRunOrStr: TypeAlias = Annotated[BrowserTypeCanaryRun | str, open_enum_validator(BrowserTypeCanaryRun)]
