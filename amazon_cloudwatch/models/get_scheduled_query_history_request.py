from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.execution_status import ExecutionStatusOrStr


class GetScheduledQueryHistoryRequest(SdkBaseModel):
    identifier: str
    """The ARN or name of the scheduled query to retrieve history for."""

    start_time: int = Field(alias="startTime")
    """The start time for the history query in Unix epoch format."""

    end_time: int = Field(alias="endTime")
    """The end time for the history query in Unix epoch format."""

    execution_statuses: Optional[list[ExecutionStatusOrStr]] = Field(default=UNSET, alias="executionStatuses")
    """An array of execution statuses to filter the history results. Only executions with the specified statuses are
    returned."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of history records to return. Valid range is 1 to 1000."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")


class GetScheduledQueryHistoryRequestDict(TypedDict):
    identifier: str
    start_time: int
    end_time: int
    execution_statuses: NotRequired[list[ExecutionStatusOrStr]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
