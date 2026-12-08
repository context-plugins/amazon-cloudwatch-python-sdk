from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .log_group import LogGroup, LogGroupDict


class DescribeLogGroupsResponse(SdkBaseModel):
    log_groups: Optional[list[LogGroup]] = Field(default=UNSET, alias="logGroups")
    """An array of structures, where each structure contains the information about one log group."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")


class DescribeLogGroupsResponseDict(TypedDict):
    log_groups: NotRequired[list[LogGroupDict]]
    next_token: NotRequired[str]
