from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .canary_run import CanaryRun, CanaryRunDict


class CanaryLastRun(SdkBaseModel):
    canary_name: Optional[str] = Field(default=UNSET, alias="CanaryName")
    """The name of the canary."""

    last_run: Optional[CanaryRun] = Field(default=UNSET, alias="LastRun")


class CanaryLastRunDict(TypedDict):
    canary_name: NotRequired[str]
    last_run: NotRequired[CanaryRunDict]
