from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .trigger_history_record import TriggerHistoryRecord, TriggerHistoryRecordDict


class GetScheduledQueryHistoryResponse(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the scheduled query."""

    scheduled_query_arn: Optional[str] = Field(default=UNSET, alias="scheduledQueryArn")
    """The ARN of the scheduled query."""

    trigger_history: Optional[list[TriggerHistoryRecord]] = Field(default=UNSET, alias="triggerHistory")
    """An array of execution history records for the scheduled query."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")


class GetScheduledQueryHistoryResponseDict(TypedDict):
    name: NotRequired[str]
    scheduled_query_arn: NotRequired[str]
    trigger_history: NotRequired[list[TriggerHistoryRecordDict]]
    next_token: NotRequired[str]
