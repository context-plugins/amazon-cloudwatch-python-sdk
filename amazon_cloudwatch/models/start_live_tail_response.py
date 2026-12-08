from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .start_live_tail_response_stream import StartLiveTailResponseStream, StartLiveTailResponseStreamDict


class StartLiveTailResponse(SdkBaseModel):
    response_stream: Optional[StartLiveTailResponseStream] = Field(default=UNSET, alias="responseStream")
    """Exactly one member is set."""


class StartLiveTailResponseDict(TypedDict):
    response_stream: NotRequired[StartLiveTailResponseStreamDict]
