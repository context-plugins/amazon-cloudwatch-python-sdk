from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListLogPatternSetsResponse(SdkBaseModel):
    resource_group_name: Optional[str] = Field(default=UNSET, alias="ResourceGroupName")
    """The name of the resource group."""

    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """The Amazon Web Services account ID for the resource group owner."""

    log_pattern_sets: Optional[list[str]] = Field(default=UNSET, alias="LogPatternSets")
    """The list of log pattern sets."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token used to retrieve the next page of results. This value is null when there are no more results to
    return."""


class ListLogPatternSetsResponseDict(TypedDict):
    resource_group_name: NotRequired[str]
    account_id: NotRequired[str]
    log_pattern_sets: NotRequired[list[str]]
    next_token: NotRequired[str]
