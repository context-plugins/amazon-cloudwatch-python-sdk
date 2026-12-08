from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FilteredLogEvent(SdkBaseModel):
    log_stream_name: Optional[str] = Field(default=UNSET, alias="logStreamName")
    """The name of the log stream to which this event belongs."""

    timestamp: Optional[int] = UNSET
    """The time the event occurred, expressed as the number of milliseconds after Jan 1, 1970 00:00:00 UTC."""

    message: Optional[str] = UNSET
    """The data contained in the log event."""

    ingestion_time: Optional[int] = Field(default=UNSET, alias="ingestionTime")
    """The time the event was ingested, expressed as the number of milliseconds after Jan 1, 1970 00:00:00 UTC."""

    event_id: Optional[str] = Field(default=UNSET, alias="eventId")
    """The ID of the event."""


class FilteredLogEventDict(TypedDict):
    log_stream_name: NotRequired[str]
    timestamp: NotRequired[int]
    message: NotRequired[str]
    ingestion_time: NotRequired[int]
    event_id: NotRequired[str]
