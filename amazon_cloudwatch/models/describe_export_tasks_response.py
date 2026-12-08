from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .export_task import ExportTask, ExportTaskDict


class DescribeExportTasksResponse(SdkBaseModel):
    export_tasks: Optional[list[ExportTask]] = Field(default=UNSET, alias="exportTasks")
    """The export tasks."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")


class DescribeExportTasksResponseDict(TypedDict):
    export_tasks: NotRequired[list[ExportTaskDict]]
    next_token: NotRequired[str]
