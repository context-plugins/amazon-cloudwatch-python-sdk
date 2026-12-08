from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .subscription_filter import SubscriptionFilter, SubscriptionFilterDict


class DescribeSubscriptionFiltersResponse(SdkBaseModel):
    subscription_filters: Optional[list[SubscriptionFilter]] = Field(default=UNSET, alias="subscriptionFilters")
    """The subscription filters."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")


class DescribeSubscriptionFiltersResponseDict(TypedDict):
    subscription_filters: NotRequired[list[SubscriptionFilterDict]]
    next_token: NotRequired[str]
