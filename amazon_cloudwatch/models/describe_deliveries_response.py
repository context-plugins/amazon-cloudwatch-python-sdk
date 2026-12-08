from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .delivery import Delivery, DeliveryDict


class DescribeDeliveriesResponse(SdkBaseModel):
    deliveries: Optional[list[Delivery]] = UNSET
    """An array of structures. Each structure contains information about one delivery in the account."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")


class DescribeDeliveriesResponseDict(TypedDict):
    deliveries: NotRequired[list[DeliveryDict]]
    next_token: NotRequired[str]
