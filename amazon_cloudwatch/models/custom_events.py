from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CustomEvents(SdkBaseModel):
    status: Optional[str] = Field(default=UNSET, alias="Status")
    """Specifies whether this app monitor allows the web client to define and send custom events. The default is for
    custom events to be DISABLED."""


class CustomEventsDict(TypedDict):
    status: NotRequired[str]
