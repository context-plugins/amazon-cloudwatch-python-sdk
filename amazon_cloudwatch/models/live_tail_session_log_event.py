from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LiveTailSessionLogEvent(SdkBaseModel):
    log_stream_name: Optional[str] = Field(default=UNSET, alias="logStreamName")
    """The name of the log stream that ingested this log event."""

    log_group_identifier: Optional[str] = Field(default=UNSET, alias="logGroupIdentifier")
    """The name or ARN of the log group that ingested this log event."""

    message: Optional[str] = UNSET
    """The log event message text."""

    timestamp: Optional[int] = UNSET
    """The timestamp specifying when this log event was created."""

    ingestion_time: Optional[int] = Field(default=UNSET, alias="ingestionTime")
    """The timestamp specifying when this log event was ingested into the log group."""


class LiveTailSessionLogEventDict(TypedDict):
    log_stream_name: NotRequired[str]
    log_group_identifier: NotRequired[str]
    message: NotRequired[str]
    timestamp: NotRequired[int]
    ingestion_time: NotRequired[int]
