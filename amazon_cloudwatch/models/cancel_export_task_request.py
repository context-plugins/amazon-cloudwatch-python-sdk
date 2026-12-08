from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CancelExportTaskRequest(SdkBaseModel):
    task_id: str = Field(alias="taskId")
    """The ID of the export task."""


class CancelExportTaskRequestDict(TypedDict):
    task_id: str
