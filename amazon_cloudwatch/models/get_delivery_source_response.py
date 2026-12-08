from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .delivery_source import DeliverySource, DeliverySourceDict


class GetDeliverySourceResponse(SdkBaseModel):
    delivery_source: Optional[DeliverySource] = Field(default=UNSET, alias="deliverySource")


class GetDeliverySourceResponseDict(TypedDict):
    delivery_source: NotRequired[DeliverySourceDict]
