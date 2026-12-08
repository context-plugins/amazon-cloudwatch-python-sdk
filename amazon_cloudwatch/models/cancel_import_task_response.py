from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.import_status import ImportStatusOrStr
from .import_statistics import ImportStatistics, ImportStatisticsDict


class CancelImportTaskResponse(SdkBaseModel):
    import_id: Optional[str] = Field(default=UNSET, alias="importId")
    """The ID of the cancelled import task."""

    import_statistics: Optional[ImportStatistics] = Field(default=UNSET, alias="importStatistics")
    import_status: Optional[ImportStatusOrStr] = Field(default=UNSET, alias="importStatus")
    """The final status of the import task. This will be set to CANCELLED."""

    creation_time: Optional[int] = Field(default=UNSET, alias="creationTime")
    """The timestamp when the import task was created, expressed as the number of milliseconds after Jan 1, 1970
    00:00:00 UTC."""

    last_updated_time: Optional[int] = Field(default=UNSET, alias="lastUpdatedTime")
    """The timestamp when the import task was cancelled, expressed as the number of milliseconds after Jan 1, 1970
    00:00:00 UTC."""


class CancelImportTaskResponseDict(TypedDict):
    import_id: NotRequired[str]
    import_statistics: NotRequired[ImportStatisticsDict]
    import_status: NotRequired[ImportStatusOrStr]
    creation_time: NotRequired[int]
    last_updated_time: NotRequired[int]
