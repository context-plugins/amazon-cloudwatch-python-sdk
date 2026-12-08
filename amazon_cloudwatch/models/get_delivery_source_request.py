from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetDeliverySourceRequest(SdkBaseModel):
    name: str
    """The name of the delivery source that you want to retrieve."""


class GetDeliverySourceRequestDict(TypedDict):
    name: str
