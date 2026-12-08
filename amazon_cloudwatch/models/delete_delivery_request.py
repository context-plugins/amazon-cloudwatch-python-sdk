from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteDeliveryRequest(SdkBaseModel):
    id: str
    """The unique ID of the delivery to delete. You can find the ID of a delivery with the DescribeDeliveries
    operation."""


class DeleteDeliveryRequestDict(TypedDict):
    id: str
