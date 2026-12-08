from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PutDeliveryDestinationPolicyRequest(SdkBaseModel):
    delivery_destination_name: str = Field(alias="deliveryDestinationName")
    """The name of the delivery destination to assign this policy to."""

    delivery_destination_policy: str = Field(alias="deliveryDestinationPolicy")
    """The contents of the policy."""


class PutDeliveryDestinationPolicyRequestDict(TypedDict):
    delivery_destination_name: str
    delivery_destination_policy: str
