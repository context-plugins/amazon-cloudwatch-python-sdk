from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .live_tail_session_log_event import LiveTailSessionLogEvent, LiveTailSessionLogEventDict
from .live_tail_session_metadata import LiveTailSessionMetadata, LiveTailSessionMetadataDict


class LiveTailSessionUpdate(SdkBaseModel):
    session_metadata: Optional[LiveTailSessionMetadata] = Field(default=UNSET, alias="sessionMetadata")
    session_results: Optional[list[LiveTailSessionLogEvent]] = Field(default=UNSET, alias="sessionResults")
    """An array, where each member of the array includes the information for one log event in the Live Tail session. A
    sessionResults array can include as many as 500 log events. If the number of log events matching the request exceeds
    500 per second, the log events are sampled down to 500 log events to be included in each sessionUpdate structure."""


class LiveTailSessionUpdateDict(TypedDict):
    session_metadata: NotRequired[LiveTailSessionMetadataDict]
    session_results: NotRequired[list[LiveTailSessionLogEventDict]]
