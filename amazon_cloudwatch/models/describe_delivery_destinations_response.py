from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .delivery_destination import DeliveryDestination, DeliveryDestinationDict


class DescribeDeliveryDestinationsResponse(SdkBaseModel):
    delivery_destinations: Optional[list[DeliveryDestination]] = Field(default=UNSET, alias="deliveryDestinations")
    """An array of structures. Each structure contains information about one delivery destination in the account."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")


class DescribeDeliveryDestinationsResponseDict(TypedDict):
    delivery_destinations: NotRequired[list[DeliveryDestinationDict]]
    next_token: NotRequired[str]
