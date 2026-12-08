from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .output_log_event import OutputLogEvent, OutputLogEventDict


class GetLogEventsResponse(SdkBaseModel):
    events: Optional[list[OutputLogEvent]] = UNSET
    """The events."""

    next_forward_token: Optional[str] = Field(default=UNSET, alias="nextForwardToken")
    """The token for the next set of items in the forward direction. The token expires after 24 hours. If you have
    reached the end of the stream, it returns the same token you passed in."""

    next_backward_token: Optional[str] = Field(default=UNSET, alias="nextBackwardToken")
    """The token for the next set of items in the backward direction. The token expires after 24 hours. This token is
    not null. If you have reached the end of the stream, it returns the same token you passed in."""


class GetLogEventsResponseDict(TypedDict):
    events: NotRequired[list[OutputLogEventDict]]
    next_forward_token: NotRequired[str]
    next_backward_token: NotRequired[str]
