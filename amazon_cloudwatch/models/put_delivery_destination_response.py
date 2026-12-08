from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .delivery_destination import DeliveryDestination, DeliveryDestinationDict


class PutDeliveryDestinationResponse(SdkBaseModel):
    delivery_destination: Optional[DeliveryDestination] = Field(default=UNSET, alias="deliveryDestination")


class PutDeliveryDestinationResponseDict(TypedDict):
    delivery_destination: NotRequired[DeliveryDestinationDict]
