from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .export_task_execution_info import ExportTaskExecutionInfo, ExportTaskExecutionInfoDict
from .export_task_status import ExportTaskStatus, ExportTaskStatusDict


class ExportTask(SdkBaseModel):
    task_id: Optional[str] = Field(default=UNSET, alias="taskId")
    """The ID of the export task."""

    task_name: Optional[str] = Field(default=UNSET, alias="taskName")
    """The name of the export task."""

    log_group_name: Optional[str] = Field(default=UNSET, alias="logGroupName")
    """The name of the log group from which logs data was exported."""

    from_: Optional[int] = Field(default=UNSET, alias="from")
    """The start time, expressed as the number of milliseconds after Jan 1, 1970 00:00:00 UTC. Events with a timestamp
    before this time are not exported."""

    to: Optional[int] = UNSET
    """The end time, expressed as the number of milliseconds after Jan 1, 1970 00:00:00 UTC. Events with a timestamp
    later than this time are not exported."""

    destination: Optional[str] = UNSET
    """The name of the S3 bucket to which the log data was exported."""

    destination_prefix: Optional[str] = Field(default=UNSET, alias="destinationPrefix")
    """The prefix that was used as the start of Amazon S3 key for every object exported."""

    status: Optional[ExportTaskStatus] = UNSET
    execution_info: Optional[ExportTaskExecutionInfo] = Field(default=UNSET, alias="executionInfo")


class ExportTaskDict(TypedDict):
    task_id: NotRequired[str]
    task_name: NotRequired[str]
    log_group_name: NotRequired[str]
    from_: NotRequired[int]
    to: NotRequired[int]
    destination: NotRequired[str]
    destination_prefix: NotRequired[str]
    status: NotRequired[ExportTaskStatusDict]
    execution_info: NotRequired[ExportTaskExecutionInfoDict]
