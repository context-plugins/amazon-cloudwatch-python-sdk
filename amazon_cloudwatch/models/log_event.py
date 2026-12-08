from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LogEvent(SdkBaseModel):
    timestamp: Optional[int] = UNSET
    """The time stamp of the log event."""

    message: Optional[str] = UNSET
    """The message content of the log event."""


class LogEventDict(TypedDict):
    timestamp: NotRequired[int]
    message: NotRequired[str]
