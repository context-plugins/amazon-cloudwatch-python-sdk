from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.import_status_describe_import_tasks_request import ImportStatusDescribeImportTasksRequestOrStr


class DescribeImportTasksRequest(SdkBaseModel):
    import_id: Optional[str] = Field(default=UNSET, alias="importId")
    """Optional filter to describe a specific import task by its ID."""

    import_status: Optional[ImportStatusDescribeImportTasksRequestOrStr] = Field(default=UNSET, alias="importStatus")
    """Optional filter to list imports by their status. Valid values are IN_PROGRESS, CANCELLED, COMPLETED and
    FAILED."""

    import_source_arn: Optional[str] = Field(default=UNSET, alias="importSourceArn")
    """Optional filter to list imports from a specific source"""

    limit: Optional[int] = UNSET
    """The maximum number of import tasks to return in the response. Default: 50"""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token for the next set of results."""


class DescribeImportTasksRequestDict(TypedDict):
    import_id: NotRequired[str]
    import_status: NotRequired[ImportStatusDescribeImportTasksRequestOrStr]
    import_source_arn: NotRequired[str]
    limit: NotRequired[int]
    next_token: NotRequired[str]
