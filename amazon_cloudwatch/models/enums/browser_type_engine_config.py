from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BrowserTypeEngineConfig(str, Enum):
    """The browser type associated with this engine configuration."""

    CHROME = "CHROME"
    FIREFOX = "FIREFOX"

    __str__ = str.__str__


BrowserTypeEngineConfigOrStr: TypeAlias = Annotated[
    BrowserTypeEngineConfig | str, open_enum_validator(BrowserTypeEngineConfig)
]
