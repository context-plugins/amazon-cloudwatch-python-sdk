from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .base_screenshot import BaseScreenshot, BaseScreenshotDict
from .enums.browser_type_variant_istchr import BrowserTypeVariantIstchrOrStr


class VisualReferenceInput(SdkBaseModel):
    base_screenshots: Optional[list[BaseScreenshot]] = Field(default=UNSET, alias="BaseScreenshots")
    """An array of screenshots that will be used as the baseline for visual monitoring in future runs of this canary. If
    there is a screenshot that you don't want to be used for visual monitoring, remove it from this array."""

    base_canary_run_id: str = Field(alias="BaseCanaryRunId")
    """Specifies which canary run to use the screenshots from as the baseline for future visual monitoring with this
    canary. Valid values are nextrun to use the screenshots from the next run after this update is made, lastrun to use
    the screenshots from the most recent run before this update was made, or the value of Id in the CanaryRun from a run
    of this a canary in the past 31 days. If you specify the Id of a canary run older than 31 days, the operation
    returns a 400 validation exception error.."""

    browser_type: Optional[BrowserTypeVariantIstchrOrStr] = Field(default=UNSET, alias="BrowserType")
    """The browser type associated with this visual reference."""


class VisualReferenceInputDict(TypedDict):
    base_screenshots: NotRequired[list[BaseScreenshotDict]]
    base_canary_run_id: str
    browser_type: NotRequired[BrowserTypeVariantIstchrOrStr]
