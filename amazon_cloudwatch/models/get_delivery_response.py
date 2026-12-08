from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .delivery import Delivery, DeliveryDict


class GetDeliveryResponse(SdkBaseModel):
    delivery: Optional[Delivery] = UNSET


class GetDeliveryResponseDict(TypedDict):
    delivery: NotRequired[DeliveryDict]
