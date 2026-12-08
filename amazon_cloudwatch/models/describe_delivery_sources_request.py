from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeDeliverySourcesRequest(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    limit: Optional[int] = UNSET
    """Optionally specify the maximum number of delivery sources to return in the response."""

    resource_arns: Optional[list[str]] = Field(default=UNSET, alias="resourceArns")
    """An array of Amazon Resource Names (ARNs) that filters the results to delivery sources associated with any
    specified ARN."""


class DescribeDeliverySourcesRequestDict(TypedDict):
    next_token: NotRequired[str]
    limit: NotRequired[int]
    resource_arns: NotRequired[list[str]]
