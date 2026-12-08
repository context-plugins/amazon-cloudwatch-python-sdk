from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class InputLogEvent(SdkBaseModel):
    timestamp: int
    """The time the event occurred, expressed as the number of milliseconds after Jan 1, 1970 00:00:00 UTC."""

    message: str
    """The raw event message. Each log event can be no larger than 1 MB."""


class InputLogEventDict(TypedDict):
    timestamp: int
    message: str
