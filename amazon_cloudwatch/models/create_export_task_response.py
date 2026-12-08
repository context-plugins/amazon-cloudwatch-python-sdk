from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateExportTaskResponse(SdkBaseModel):
    task_id: Optional[str] = Field(default=UNSET, alias="taskId")
    """The ID of the export task."""


class CreateExportTaskResponseDict(TypedDict):
    task_id: NotRequired[str]
