from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_code_amazon_cloud_watch_export_task_api import StatusCodeAmazonCloudWatchExportTaskApiOrStr


class DescribeExportTasksRequest(SdkBaseModel):
    task_id: Optional[str] = Field(default=UNSET, alias="taskId")
    """The ID of the export task. Specifying a task ID filters the results to one or zero export tasks."""

    status_code: Optional[StatusCodeAmazonCloudWatchExportTaskApiOrStr] = Field(default=UNSET, alias="statusCode")
    """The status code of the export task. Specifying a status code filters the results to zero or more export tasks."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next set of items to return. (You received this token from a previous call.)"""

    limit: Optional[int] = UNSET
    """The maximum number of items returned. If you don't specify a value, the default is up to 50 items."""


class DescribeExportTasksRequestDict(TypedDict):
    task_id: NotRequired[str]
    status_code: NotRequired[StatusCodeAmazonCloudWatchExportTaskApiOrStr]
    next_token: NotRequired[str]
    limit: NotRequired[int]
