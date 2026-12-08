from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .canary import Canary, CanaryDict


class DescribeCanariesResponse(SdkBaseModel):
    canaries: Optional[list[Canary]] = Field(default=UNSET, alias="Canaries")
    """Returns an array. Each item in the array contains the full information about one canary."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token that indicates that there is more data available. You can use this token in a subsequent DescribeCanaries
    operation to retrieve the next set of results."""


class DescribeCanariesResponseDict(TypedDict):
    canaries: NotRequired[list[CanaryDict]]
    next_token: NotRequired[str]
