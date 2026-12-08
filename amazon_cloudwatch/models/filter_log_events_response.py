from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filtered_log_event import FilteredLogEvent, FilteredLogEventDict
from .searched_log_stream import SearchedLogStream, SearchedLogStreamDict


class FilterLogEventsResponse(SdkBaseModel):
    events: Optional[list[FilteredLogEvent]] = UNSET
    """The matched events."""

    searched_log_streams: Optional[list[SearchedLogStream]] = Field(default=UNSET, alias="searchedLogStreams")
    """Important As of May 15, 2020, this parameter is no longer supported. This parameter returns an empty list.
    Indicates which log streams have been searched and whether each has been searched completely."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next set of items in the sorting direction specified by the startFromHead parameter in the
    first request. The token expires after 24 hours. If the results don't include a nextToken, then pagination is
    finished."""


class FilterLogEventsResponseDict(TypedDict):
    events: NotRequired[list[FilteredLogEventDict]]
    searched_log_streams: NotRequired[list[SearchedLogStreamDict]]
    next_token: NotRequired[str]
