from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .delivery_source import DeliverySource, DeliverySourceDict


class PutDeliverySourceResponse(SdkBaseModel):
    delivery_source: Optional[DeliverySource] = Field(default=UNSET, alias="deliverySource")


class PutDeliverySourceResponseDict(TypedDict):
    delivery_source: NotRequired[DeliverySourceDict]
