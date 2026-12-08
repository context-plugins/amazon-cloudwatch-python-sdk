from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetDeliveryDestinationRequest(SdkBaseModel):
    name: str
    """The name of the delivery destination that you want to retrieve."""


class GetDeliveryDestinationRequestDict(TypedDict):
    name: str
