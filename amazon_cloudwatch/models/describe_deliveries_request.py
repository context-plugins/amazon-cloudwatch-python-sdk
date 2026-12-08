from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeDeliveriesRequest(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    limit: Optional[int] = UNSET
    """Optionally specify the maximum number of deliveries to return in the response."""

    delivery_source_names: Optional[list[str]] = Field(default=UNSET, alias="deliverySourceNames")
    """An array of delivery source names that filters the results to deliveries associated with any specified delivery
    source."""


class DescribeDeliveriesRequestDict(TypedDict):
    next_token: NotRequired[str]
    limit: NotRequired[int]
    delivery_source_names: NotRequired[list[str]]
