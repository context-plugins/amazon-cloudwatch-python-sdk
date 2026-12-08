from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.execution_status_trigger_history_record import ExecutionStatusTriggerHistoryRecordOrStr
from .scheduled_query_destination import ScheduledQueryDestination, ScheduledQueryDestinationDict


class TriggerHistoryRecord(SdkBaseModel):
    query_id: Optional[str] = Field(default=UNSET, alias="queryId")
    """The unique identifier for this query execution."""

    execution_status: Optional[ExecutionStatusTriggerHistoryRecordOrStr] = Field(default=UNSET, alias="executionStatus")
    """The execution status of the scheduled query run."""

    triggered_timestamp: Optional[int] = Field(default=UNSET, alias="triggeredTimestamp")
    """The timestamp when the scheduled query execution was triggered."""

    error_message: Optional[str] = Field(default=UNSET, alias="errorMessage")
    """Error message if the query execution failed."""

    destinations: Optional[list[ScheduledQueryDestination]] = UNSET
    """Information about destination processing for this query execution."""


class TriggerHistoryRecordDict(TypedDict):
    query_id: NotRequired[str]
    execution_status: NotRequired[ExecutionStatusTriggerHistoryRecordOrStr]
    triggered_timestamp: NotRequired[int]
    error_message: NotRequired[str]
    destinations: NotRequired[list[ScheduledQueryDestinationDict]]
