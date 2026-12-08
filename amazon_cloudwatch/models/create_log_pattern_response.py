from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .log_pattern import LogPattern, LogPatternDict


class CreateLogPatternResponse(SdkBaseModel):
    log_pattern: Optional[LogPattern] = Field(default=UNSET, alias="LogPattern")
    resource_group_name: Optional[str] = Field(default=UNSET, alias="ResourceGroupName")
    """The name of the resource group."""


class CreateLogPatternResponseDict(TypedDict):
    log_pattern: NotRequired[LogPatternDict]
    resource_group_name: NotRequired[str]
