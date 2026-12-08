from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BrowserTypeCanariesLastRunRequest(str, Enum):
    """The type of browser to use for the canary run."""

    CHROME = "CHROME"
    FIREFOX = "FIREFOX"

    __str__ = str.__str__


BrowserTypeCanariesLastRunRequestOrStr: TypeAlias = Annotated[
    BrowserTypeCanariesLastRunRequest | str, open_enum_validator(BrowserTypeCanariesLastRunRequest)
]
