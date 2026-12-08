from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .open_search_resource_status import OpenSearchResourceStatus, OpenSearchResourceStatusDict


class OpenSearchDataSource(SdkBaseModel):
    data_source_name: Optional[str] = Field(default=UNSET, alias="dataSourceName")
    """The name of the OpenSearch Service data source."""

    status: Optional[OpenSearchResourceStatus] = UNSET


class OpenSearchDataSourceDict(TypedDict):
    data_source_name: NotRequired[str]
    status: NotRequired[OpenSearchResourceStatusDict]
