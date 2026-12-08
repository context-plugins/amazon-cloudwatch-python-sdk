from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.browser_type import BrowserTypeOrStr


class BrowserConfig(SdkBaseModel):
    browser_type: Optional[BrowserTypeOrStr] = Field(default=UNSET, alias="BrowserType")
    """The browser type associated with this browser configuration."""


class BrowserConfigDict(TypedDict):
    browser_type: NotRequired[BrowserTypeOrStr]
