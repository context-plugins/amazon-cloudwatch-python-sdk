from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteDeliveryDestinationPolicyRequest(SdkBaseModel):
    delivery_destination_name: str = Field(alias="deliveryDestinationName")
    """The name of the delivery destination that you want to delete the policy for."""


class DeleteDeliveryDestinationPolicyRequestDict(TypedDict):
    delivery_destination_name: str
