from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .configuration_event import ConfigurationEvent, ConfigurationEventDict


class ListConfigurationHistoryResponse(SdkBaseModel):
    event_list: Optional[list[ConfigurationEvent]] = Field(default=UNSET, alias="EventList")
    """The list of configuration events and their corresponding details."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The NextToken value to include in a future ListConfigurationHistory request. When the results of a
    ListConfigurationHistory request exceed MaxResults, this value can be used to retrieve the next page of results.
    This value is null when there are no more results to return."""


class ListConfigurationHistoryResponseDict(TypedDict):
    event_list: NotRequired[list[ConfigurationEventDict]]
    next_token: NotRequired[str]
