from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.visibility_list_problems_request import VisibilityListProblemsRequestOrStr


class ListProblemsRequest(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """The Amazon Web Services account ID for the resource group owner."""

    resource_group_name: Optional[str] = Field(default=UNSET, alias="ResourceGroupName")
    """The name of the resource group."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """The time when the problem was detected, in epoch seconds. If you don't specify a time frame for the request,
    problems within the past seven days are returned."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndTime")
    """The time when the problem ended, in epoch seconds. If not specified, problems within the past seven days are
    returned."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return in a single call. To retrieve the remaining results, make another call
    with the returned NextToken value."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to request the next page of results."""

    component_name: Optional[str] = Field(default=UNSET, alias="ComponentName")
    """The name of the component."""

    visibility: Optional[VisibilityListProblemsRequestOrStr] = Field(default=UNSET, alias="Visibility")
    """Specifies whether or not you can view the problem. If not specified, visible and ignored problems are
    returned."""


class ListProblemsRequestDict(TypedDict):
    account_id: NotRequired[str]
    resource_group_name: NotRequired[str]
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    component_name: NotRequired[str]
    visibility: NotRequired[VisibilityListProblemsRequestOrStr]
