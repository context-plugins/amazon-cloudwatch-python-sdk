from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .log_pattern import LogPattern, LogPatternDict


class DescribeLogPatternResponse(SdkBaseModel):
    resource_group_name: Optional[str] = Field(default=UNSET, alias="ResourceGroupName")
    """The name of the resource group."""

    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """The Amazon Web Services account ID for the resource group owner."""

    log_pattern: Optional[LogPattern] = Field(default=UNSET, alias="LogPattern")


class DescribeLogPatternResponseDict(TypedDict):
    resource_group_name: NotRequired[str]
    account_id: NotRequired[str]
    log_pattern: NotRequired[LogPatternDict]
