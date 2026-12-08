from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .delivery_source import DeliverySource, DeliverySourceDict


class DescribeDeliverySourcesResponse(SdkBaseModel):
    delivery_sources: Optional[list[DeliverySource]] = Field(default=UNSET, alias="deliverySources")
    """An array of structures. Each structure contains information about one delivery source in the account."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")


class DescribeDeliverySourcesResponseDict(TypedDict):
    delivery_sources: NotRequired[list[DeliverySourceDict]]
    next_token: NotRequired[str]
