from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .get_log_object_response_stream import GetLogObjectResponseStream, GetLogObjectResponseStreamDict


class GetLogObjectResponse(SdkBaseModel):
    field_stream: Optional[GetLogObjectResponseStream] = Field(default=UNSET, alias="fieldStream")
    """Exactly one member is set."""


class GetLogObjectResponseDict(TypedDict):
    field_stream: NotRequired[GetLogObjectResponseStreamDict]
