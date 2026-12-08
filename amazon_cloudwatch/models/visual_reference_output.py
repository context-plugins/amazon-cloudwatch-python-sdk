from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .base_screenshot import BaseScreenshot, BaseScreenshotDict
from .enums.browser_type_variant_istchr import BrowserTypeVariantIstchrOrStr


class VisualReferenceOutput(SdkBaseModel):
    base_screenshots: Optional[list[BaseScreenshot]] = Field(default=UNSET, alias="BaseScreenshots")
    """An array of screenshots that are used as the baseline for comparisons during visual monitoring."""

    base_canary_run_id: Optional[str] = Field(default=UNSET, alias="BaseCanaryRunId")
    """The ID of the canary run that produced the baseline screenshots that are used for visual monitoring comparisons
    by this canary."""

    browser_type: Optional[BrowserTypeVariantIstchrOrStr] = Field(default=UNSET, alias="BrowserType")
    """The browser type associated with this visual reference."""


class VisualReferenceOutputDict(TypedDict):
    base_screenshots: NotRequired[list[BaseScreenshotDict]]
    base_canary_run_id: NotRequired[str]
    browser_type: NotRequired[BrowserTypeVariantIstchrOrStr]
