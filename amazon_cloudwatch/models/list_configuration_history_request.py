from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.event_status import EventStatusOrStr


class ListConfigurationHistoryRequest(SdkBaseModel):
    resource_group_name: Optional[str] = Field(default=UNSET, alias="ResourceGroupName")
    """Resource group to which the application belongs."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """The start time of the event."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndTime")
    """The end time of the event."""

    event_status: Optional[EventStatusOrStr] = Field(default=UNSET, alias="EventStatus")
    """The status of the configuration update event. Possible values include INFO, WARN, and ERROR."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results returned by ListConfigurationHistory in paginated output. When this parameter is
    used, ListConfigurationHistory returns only MaxResults in a single page along with a NextToken response element. The
    remaining results of the initial request can be seen by sending another ListConfigurationHistory request with the
    returned NextToken value. If this parameter is not used, then ListConfigurationHistory returns all results."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The NextToken value returned from a previous paginated ListConfigurationHistory request where MaxResults was used
    and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that
    returned the NextToken value. This value is null when there are no more results to return."""

    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """The Amazon Web Services account ID for the resource group owner."""


class ListConfigurationHistoryRequestDict(TypedDict):
    resource_group_name: NotRequired[str]
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    event_status: NotRequired[EventStatusOrStr]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    account_id: NotRequired[str]
