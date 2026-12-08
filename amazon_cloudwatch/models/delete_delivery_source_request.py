from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteDeliverySourceRequest(SdkBaseModel):
    name: str
    """The name of the delivery source that you want to delete."""


class DeleteDeliverySourceRequestDict(TypedDict):
    name: str
