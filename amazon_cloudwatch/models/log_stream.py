from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LogStream(SdkBaseModel):
    log_stream_name: Optional[str] = Field(default=UNSET, alias="logStreamName")
    """The name of the log stream."""

    creation_time: Optional[int] = Field(default=UNSET, alias="creationTime")
    """The creation time of the stream, expressed as the number of milliseconds after Jan 1, 1970 00:00:00 UTC."""

    first_event_timestamp: Optional[int] = Field(default=UNSET, alias="firstEventTimestamp")
    """The time of the first event, expressed as the number of milliseconds after Jan 1, 1970 00:00:00 UTC."""

    last_event_timestamp: Optional[int] = Field(default=UNSET, alias="lastEventTimestamp")
    """The time of the most recent log event in the log stream in CloudWatch Logs. This number is expressed as the
    number of milliseconds after Jan 1, 1970 00:00:00 UTC. The lastEventTime value updates on an eventual consistency
    basis. It typically updates in less than an hour from ingestion, but in rare situations might take longer."""

    last_ingestion_time: Optional[int] = Field(default=UNSET, alias="lastIngestionTime")
    """The ingestion time, expressed as the number of milliseconds after Jan 1, 1970 00:00:00 UTC The lastIngestionTime
    value updates on an eventual consistency basis. It typically updates in less than an hour after ingestion, but in
    rare situations might take longer."""

    upload_sequence_token: Optional[str] = Field(default=UNSET, alias="uploadSequenceToken")
    """The sequence token. The sequence token is now ignored in PutLogEvents actions. PutLogEvents actions are always
    accepted regardless of receiving an invalid sequence token. You don't need to obtain uploadSequenceToken to use a
    PutLogEvents action."""

    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the log stream."""

    stored_bytes: Optional[int] = Field(default=UNSET, alias="storedBytes")
    """The number of bytes stored. Important: As of June 17, 2019, this parameter is no longer supported for log
    streams, and is always reported as zero. This change applies only to log streams. The storedBytes parameter for log
    groups is not affected."""


class LogStreamDict(TypedDict):
    log_stream_name: NotRequired[str]
    creation_time: NotRequired[int]
    first_event_timestamp: NotRequired[int]
    last_event_timestamp: NotRequired[int]
    last_ingestion_time: NotRequired[int]
    upload_sequence_token: NotRequired[str]
    arn: NotRequired[str]
    stored_bytes: NotRequired[int]
