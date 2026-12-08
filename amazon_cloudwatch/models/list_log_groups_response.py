from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .log_group_summary import LogGroupSummary, LogGroupSummaryDict


class ListLogGroupsResponse(SdkBaseModel):
    log_groups: Optional[list[LogGroupSummary]] = Field(default=UNSET, alias="logGroups")
    """An array of structures, where each structure contains the information about one log group."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")


class ListLogGroupsResponseDict(TypedDict):
    log_groups: NotRequired[list[LogGroupSummaryDict]]
    next_token: NotRequired[str]
