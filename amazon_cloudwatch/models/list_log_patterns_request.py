from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListLogPatternsRequest(SdkBaseModel):
    resource_group_name: str = Field(alias="ResourceGroupName")
    """The name of the resource group."""

    pattern_set_name: Optional[str] = Field(default=UNSET, alias="PatternSetName")
    """The name of the log pattern set."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return in a single call. To retrieve the remaining results, make another call
    with the returned NextToken value."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to request the next page of results."""

    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """The Amazon Web Services account ID for the resource group owner."""


class ListLogPatternsRequestDict(TypedDict):
    resource_group_name: str
    pattern_set_name: NotRequired[str]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    account_id: NotRequired[str]
