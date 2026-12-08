from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_source import DataSource, DataSourceDict
from .enums.status_amazon_cloud_watch_source_api import StatusAmazonCloudWatchSourceApiOrStr


class S3TableIntegrationSource(SdkBaseModel):
    identifier: Optional[str] = UNSET
    """The unique identifier for this data source association."""

    data_source: Optional[DataSource] = Field(default=UNSET, alias="dataSource")
    status: Optional[StatusAmazonCloudWatchSourceApiOrStr] = UNSET
    """The current status of the data source association."""

    status_reason: Optional[str] = Field(default=UNSET, alias="statusReason")
    """Additional information about the status of the data source association."""

    created_time_stamp: Optional[int] = Field(default=UNSET, alias="createdTimeStamp")
    """The timestamp when the data source association was created."""

    parent_source_identifier: Optional[str] = Field(default=UNSET, alias="parentSourceIdentifier")
    """The identifier of the parent data source for this association."""


class S3TableIntegrationSourceDict(TypedDict):
    identifier: NotRequired[str]
    data_source: NotRequired[DataSourceDict]
    status: NotRequired[StatusAmazonCloudWatchSourceApiOrStr]
    status_reason: NotRequired[str]
    created_time_stamp: NotRequired[int]
    parent_source_identifier: NotRequired[str]
