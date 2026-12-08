from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .delivery import Delivery, DeliveryDict


class CreateDeliveryResponse(SdkBaseModel):
    delivery: Optional[Delivery] = UNSET


class CreateDeliveryResponseDict(TypedDict):
    delivery: NotRequired[DeliveryDict]
