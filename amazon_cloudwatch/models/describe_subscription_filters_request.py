from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeSubscriptionFiltersRequest(SdkBaseModel):
    log_group_name: str = Field(alias="logGroupName")
    """The name of the log group."""

    filter_name_prefix: Optional[str] = Field(default=UNSET, alias="filterNamePrefix")
    """The prefix to match. If you don't specify a value, no prefix filter is applied."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next set of items to return. (You received this token from a previous call.)"""

    limit: Optional[int] = UNSET
    """The maximum number of items returned. If you don't specify a value, the default is up to 50 items."""


class DescribeSubscriptionFiltersRequestDict(TypedDict):
    log_group_name: str
    filter_name_prefix: NotRequired[str]
    next_token: NotRequired[str]
    limit: NotRequired[int]
