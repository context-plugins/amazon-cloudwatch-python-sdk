from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ImportFilter(SdkBaseModel):
    start_event_time: Optional[int] = Field(default=UNSET, alias="startEventTime")
    """The start of the time range for events to import, expressed as the number of milliseconds after Jan 1, 1970
    00:00:00 UTC."""

    end_event_time: Optional[int] = Field(default=UNSET, alias="endEventTime")
    """The end of the time range for events to import, expressed as the number of milliseconds after Jan 1, 1970
    00:00:00 UTC."""


class ImportFilterDict(TypedDict):
    start_event_time: NotRequired[int]
    end_event_time: NotRequired[int]
