from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListMetricStreamsInput(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Include this value, if it was returned by the previous call, to get the next set of metric streams."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return in one operation."""


class ListMetricStreamsInputDict(TypedDict):
    next_token: NotRequired[str]
    max_results: NotRequired[int]
