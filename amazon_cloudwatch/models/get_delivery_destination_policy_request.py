from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetDeliveryDestinationPolicyRequest(SdkBaseModel):
    delivery_destination_name: str = Field(alias="deliveryDestinationName")
    """The name of the delivery destination that you want to retrieve the policy of."""


class GetDeliveryDestinationPolicyRequestDict(TypedDict):
    delivery_destination_name: str
