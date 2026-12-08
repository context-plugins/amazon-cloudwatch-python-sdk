from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .rejected_entity_info import RejectedEntityInfo, RejectedEntityInfoDict
from .rejected_log_events_info import RejectedLogEventsInfo, RejectedLogEventsInfoDict


class PutLogEventsResponse(SdkBaseModel):
    next_sequence_token: Optional[str] = Field(default=UNSET, alias="nextSequenceToken")
    """The next sequence token. This field has been deprecated. The sequence token is now ignored in PutLogEvents
    actions. PutLogEvents actions are always accepted even if the sequence token is not valid. You can use parallel
    PutLogEvents actions on the same log stream and you do not need to wait for the response of a previous PutLogEvents
    action to obtain the nextSequenceToken value."""

    rejected_log_events_info: Optional[RejectedLogEventsInfo] = Field(default=UNSET, alias="rejectedLogEventsInfo")
    rejected_entity_info: Optional[RejectedEntityInfo] = Field(default=UNSET, alias="rejectedEntityInfo")


class PutLogEventsResponseDict(TypedDict):
    next_sequence_token: NotRequired[str]
    rejected_log_events_info: NotRequired[RejectedLogEventsInfoDict]
    rejected_entity_info: NotRequired[RejectedEntityInfoDict]
