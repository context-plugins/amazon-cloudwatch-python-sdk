from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.import_status_import import ImportStatusImportOrStr
from .import_filter import ImportFilter, ImportFilterDict
from .import_statistics import ImportStatistics, ImportStatisticsDict


class ImportModel(SdkBaseModel):
    import_id: Optional[str] = Field(default=UNSET, alias="importId")
    """The unique identifier of the import task."""

    import_source_arn: Optional[str] = Field(default=UNSET, alias="importSourceArn")
    """The ARN of the CloudTrail Lake Event Data Store being imported from."""

    import_status: Optional[ImportStatusImportOrStr] = Field(default=UNSET, alias="importStatus")
    """The current status of the import task. Valid values are IN_PROGRESS, CANCELLED, COMPLETED and FAILED."""

    import_destination_arn: Optional[str] = Field(default=UNSET, alias="importDestinationArn")
    """The ARN of the managed CloudWatch Logs log group where the events are being imported to."""

    import_statistics: Optional[ImportStatistics] = Field(default=UNSET, alias="importStatistics")
    import_filter: Optional[ImportFilter] = Field(default=UNSET, alias="importFilter")
    creation_time: Optional[int] = Field(default=UNSET, alias="creationTime")
    """The timestamp when the import task was created, expressed as the number of milliseconds after Jan 1, 1970
    00:00:00 UTC."""

    last_updated_time: Optional[int] = Field(default=UNSET, alias="lastUpdatedTime")
    """The timestamp when the import task was last updated, expressed as the number of milliseconds after Jan 1, 1970
    00:00:00 UTC."""

    error_message: Optional[str] = Field(default=UNSET, alias="errorMessage")
    """Error message related to any failed imports"""


class ImportModelDict(TypedDict):
    import_id: NotRequired[str]
    import_source_arn: NotRequired[str]
    import_status: NotRequired[ImportStatusImportOrStr]
    import_destination_arn: NotRequired[str]
    import_statistics: NotRequired[ImportStatisticsDict]
    import_filter: NotRequired[ImportFilterDict]
    creation_time: NotRequired[int]
    last_updated_time: NotRequired[int]
    error_message: NotRequired[str]
