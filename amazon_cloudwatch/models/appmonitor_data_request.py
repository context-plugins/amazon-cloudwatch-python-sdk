from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .query_filter import QueryFilter, QueryFilterDict
from .time_range import TimeRange, TimeRangeDict


class AppmonitorDataRequest(SdkBaseModel):
    time_range: TimeRange = Field(alias="TimeRange")
    filters: Optional[list[QueryFilter]] = Field(default=UNSET, alias="Filters")
    """An array of structures that you can use to filter the results to those that match one or more sets of key-value
    pairs that you specify."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return in one operation."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Use the token returned by the previous operation to request the next page of results."""


class AppmonitorDataRequestDict(TypedDict):
    time_range: TimeRangeDict
    filters: NotRequired[list[QueryFilterDict]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
