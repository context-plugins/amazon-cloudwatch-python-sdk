from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .destination import Destination, DestinationDict


class DescribeDestinationsResponse(SdkBaseModel):
    destinations: Optional[list[Destination]] = UNSET
    """The destinations."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")


class DescribeDestinationsResponseDict(TypedDict):
    destinations: NotRequired[list[DestinationDict]]
    next_token: NotRequired[str]
