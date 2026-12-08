from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetLogRecordResponse(SdkBaseModel):
    log_record: Optional[dict[str, str]] = Field(default=UNSET, alias="logRecord")
    """The requested log event, as a JSON string."""


class GetLogRecordResponseDict(TypedDict):
    log_record: NotRequired[dict[str, str]]
