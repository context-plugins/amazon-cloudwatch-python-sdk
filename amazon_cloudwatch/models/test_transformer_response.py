from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .transformed_log_record import TransformedLogRecord, TransformedLogRecordDict


class TestTransformerResponse(SdkBaseModel):
    transformed_logs: Optional[list[TransformedLogRecord]] = Field(default=UNSET, alias="transformedLogs")
    """An array where each member of the array includes both the original version and the transformed version of one of
    the log events that you input."""


class TestTransformerResponseDict(TypedDict):
    transformed_logs: NotRequired[list[TransformedLogRecordDict]]
