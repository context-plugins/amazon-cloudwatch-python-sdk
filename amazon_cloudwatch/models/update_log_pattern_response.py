from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .log_pattern import LogPattern, LogPatternDict


class UpdateLogPatternResponse(SdkBaseModel):
    resource_group_name: Optional[str] = Field(default=UNSET, alias="ResourceGroupName")
    """The name of the resource group."""

    log_pattern: Optional[LogPattern] = Field(default=UNSET, alias="LogPattern")


class UpdateLogPatternResponseDict(TypedDict):
    resource_group_name: NotRequired[str]
    log_pattern: NotRequired[LogPatternDict]
