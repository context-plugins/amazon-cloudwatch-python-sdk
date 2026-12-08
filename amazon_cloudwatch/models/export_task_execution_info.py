from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ExportTaskExecutionInfo(SdkBaseModel):
    creation_time: Optional[int] = Field(default=UNSET, alias="creationTime")
    """The creation time of the export task, expressed as the number of milliseconds after Jan 1, 1970 00:00:00 UTC."""

    completion_time: Optional[int] = Field(default=UNSET, alias="completionTime")
    """The completion time of the export task, expressed as the number of milliseconds after Jan 1, 1970 00:00:00
    UTC."""


class ExportTaskExecutionInfoDict(TypedDict):
    creation_time: NotRequired[int]
    completion_time: NotRequired[int]
