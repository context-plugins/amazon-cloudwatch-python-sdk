from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BrowserTypeVariantIstchr(str, Enum):
    """The browser type associated with this visual reference."""

    CHROME = "CHROME"
    FIREFOX = "FIREFOX"

    __str__ = str.__str__


BrowserTypeVariantIstchrOrStr: TypeAlias = Annotated[
    BrowserTypeVariantIstchr | str, open_enum_validator(BrowserTypeVariantIstchr)
]
