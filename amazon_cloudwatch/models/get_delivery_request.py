from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetDeliveryRequest(SdkBaseModel):
    id: str
    """The ID of the delivery that you want to retrieve."""


class GetDeliveryRequestDict(TypedDict):
    id: str
