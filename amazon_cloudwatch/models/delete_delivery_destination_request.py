from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteDeliveryDestinationRequest(SdkBaseModel):
    name: str
    """The name of the delivery destination that you want to delete. You can find a list of delivery destination names
    by using the DescribeDeliveryDestinations operation."""


class DeleteDeliveryDestinationRequestDict(TypedDict):
    name: str
