from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_filter import AttributeFilter, AttributeFilterDict


class ServiceStatesRequest(SdkBaseModel):
    start_time: str = Field(alias="StartTime")
    """The start of the time period to retrieve service state information for. When used in a raw HTTP Query API, it is
    formatted as epoch time in seconds. For example, 1698778057."""

    end_time: str = Field(alias="EndTime")
    """The end of the time period to retrieve service state information for. When used in a raw HTTP Query API, it is
    formatted as epoch time in seconds. For example, 1698778057."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of service states to return in one operation. If you omit this parameter, the default of 20 is
    used."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Include this value, if it was returned by the previous operation, to get the next set of service states."""

    include_linked_accounts: Optional[bool] = Field(default=UNSET, alias="IncludeLinkedAccounts")
    """If you are using this operation in a monitoring account, specify true to include service states from source
    accounts in the returned data."""

    aws_account_id: Optional[str] = Field(default=UNSET, alias="AwsAccountId")
    """The Amazon Web Services account ID to filter service states by. Use this to limit results to services from a
    specific account."""

    attribute_filters: Optional[list[AttributeFilter]] = Field(default=UNSET, alias="AttributeFilters")
    """A list of attribute filters to narrow down the services. You can filter by platform, environment, or other
    service attributes."""


class ServiceStatesRequestDict(TypedDict):
    start_time: str
    end_time: str
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    include_linked_accounts: NotRequired[bool]
    aws_account_id: NotRequired[str]
    attribute_filters: NotRequired[list[AttributeFilterDict]]
