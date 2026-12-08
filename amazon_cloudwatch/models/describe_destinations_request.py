from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeDestinationsRequest(SdkBaseModel):
    destination_name_prefix: Optional[str] = Field(default=UNSET, alias="DestinationNamePrefix")
    """The prefix to match. If you don't specify a value, no prefix filter is applied."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next set of items to return. (You received this token from a previous call.)"""

    limit: Optional[int] = UNSET
    """The maximum number of items returned. If you don't specify a value, the default maximum value of 50 items is
    used."""


class DescribeDestinationsRequestDict(TypedDict):
    destination_name_prefix: NotRequired[str]
    next_token: NotRequired[str]
    limit: NotRequired[int]
