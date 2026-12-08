from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RejectedLogEventsInfo(SdkBaseModel):
    too_new_log_event_start_index: Optional[int] = Field(default=UNSET, alias="tooNewLogEventStartIndex")
    """The index of the first log event that is too new. This field is inclusive."""

    too_old_log_event_end_index: Optional[int] = Field(default=UNSET, alias="tooOldLogEventEndIndex")
    """The index of the last log event that is too old. This field is exclusive."""

    expired_log_event_end_index: Optional[int] = Field(default=UNSET, alias="expiredLogEventEndIndex")
    """The expired log events."""


class RejectedLogEventsInfoDict(TypedDict):
    too_new_log_event_start_index: NotRequired[int]
    too_old_log_event_end_index: NotRequired[int]
    expired_log_event_end_index: NotRequired[int]
