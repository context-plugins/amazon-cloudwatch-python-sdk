from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.browser_type_engine_config import BrowserTypeEngineConfigOrStr


class EngineConfig(SdkBaseModel):
    engine_arn: Optional[str] = Field(default=UNSET, alias="EngineArn")
    """Each engine configuration contains the ARN of the Lambda function that is used as the canary's engine for a
    specific browser type."""

    browser_type: Optional[BrowserTypeEngineConfigOrStr] = Field(default=UNSET, alias="BrowserType")
    """The browser type associated with this engine configuration."""


class EngineConfigDict(TypedDict):
    engine_arn: NotRequired[str]
    browser_type: NotRequired[BrowserTypeEngineConfigOrStr]
