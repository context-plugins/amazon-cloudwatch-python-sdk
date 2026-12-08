from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .live_tail_session_start import LiveTailSessionStart, LiveTailSessionStartDict
from .live_tail_session_update import LiveTailSessionUpdate, LiveTailSessionUpdateDict
from .session_streaming_exception import SessionStreamingException, SessionStreamingExceptionDict
from .session_timeout_exception import SessionTimeoutException, SessionTimeoutExceptionDict


class StartLiveTailResponseStream(SdkBaseModel):
    """Exactly one member is set."""

    session_start: Optional[LiveTailSessionStart] = Field(default=UNSET, alias="sessionStart")
    session_update: Optional[LiveTailSessionUpdate] = Field(default=UNSET, alias="sessionUpdate")
    session_timeout_exception: Optional[SessionTimeoutException] = Field(default=UNSET, alias="SessionTimeoutException")
    session_streaming_exception: Optional[SessionStreamingException] = Field(
        default=UNSET, alias="SessionStreamingException"
    )


class StartLiveTailResponseStreamDict(TypedDict):
    session_start: NotRequired[LiveTailSessionStartDict]
    session_update: NotRequired[LiveTailSessionUpdateDict]
    session_timeout_exception: NotRequired[SessionTimeoutExceptionDict]
    session_streaming_exception: NotRequired[SessionStreamingExceptionDict]
