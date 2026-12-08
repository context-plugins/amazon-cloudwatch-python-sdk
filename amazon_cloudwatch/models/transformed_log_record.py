from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TransformedLogRecord(SdkBaseModel):
    event_number: Optional[int] = Field(default=UNSET, alias="eventNumber")
    """The event number."""

    event_message: Optional[str] = Field(default=UNSET, alias="eventMessage")
    """The original log event message before it was transformed."""

    transformed_event_message: Optional[str] = Field(default=UNSET, alias="transformedEventMessage")
    """The log event message after being transformed."""


class TransformedLogRecordDict(TypedDict):
    event_number: NotRequired[int]
    event_message: NotRequired[str]
    transformed_event_message: NotRequired[str]
