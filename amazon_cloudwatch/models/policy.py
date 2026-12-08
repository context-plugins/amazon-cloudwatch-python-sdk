from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Policy(SdkBaseModel):
    delivery_destination_policy: Optional[str] = Field(default=UNSET, alias="deliveryDestinationPolicy")
    """The contents of the delivery destination policy."""


class PolicyDict(TypedDict):
    delivery_destination_policy: NotRequired[str]
