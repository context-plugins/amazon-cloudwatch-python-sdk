from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .group_summary import GroupSummary, GroupSummaryDict


class ListAssociatedGroupsResponse(SdkBaseModel):
    groups: Optional[list[GroupSummary]] = Field(default=UNSET, alias="Groups")
    """An array of structures that contain information about the groups that this canary is associated with."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token that indicates that there is more data available. You can use this token in a subsequent
    ListAssociatedGroups operation to retrieve the next set of results."""


class ListAssociatedGroupsResponseDict(TypedDict):
    groups: NotRequired[list[GroupSummaryDict]]
    next_token: NotRequired[str]
