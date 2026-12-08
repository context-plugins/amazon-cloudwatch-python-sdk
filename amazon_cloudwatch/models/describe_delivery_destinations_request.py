from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeDeliveryDestinationsRequest(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    limit: Optional[int] = UNSET
    """Optionally specify the maximum number of delivery destinations to return in the response."""

    names: Optional[list[str]] = UNSET
    """An array of delivery destination names that filters the results to delivery destinations with any specified
    name."""


class DescribeDeliveryDestinationsRequestDict(TypedDict):
    next_token: NotRequired[str]
    limit: NotRequired[int]
    names: NotRequired[list[str]]
