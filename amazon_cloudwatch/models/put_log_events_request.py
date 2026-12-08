from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .input_log_event import InputLogEvent, InputLogEventDict
from .logs_entity import LogsEntity, LogsEntityDict


class PutLogEventsRequest(SdkBaseModel):
    log_group_name: str = Field(alias="logGroupName")
    """The name of the log group."""

    log_stream_name: str = Field(alias="logStreamName")
    """The name of the log stream."""

    log_events: list[InputLogEvent] = Field(alias="logEvents")
    """The log events."""

    sequence_token: Optional[str] = Field(default=UNSET, alias="sequenceToken")
    """The sequence token obtained from the response of the previous PutLogEvents call. The sequenceToken parameter is
    now ignored in PutLogEvents actions. PutLogEvents actions are now accepted and never return
    InvalidSequenceTokenException or DataAlreadyAcceptedException even if the sequence token is not valid."""

    entity: Optional[LogsEntity] = UNSET


class PutLogEventsRequestDict(TypedDict):
    log_group_name: str
    log_stream_name: str
    log_events: list[InputLogEventDict]
    sequence_token: NotRequired[str]
    entity: NotRequired[LogsEntityDict]
