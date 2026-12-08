from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetLogFieldsRequest(SdkBaseModel):
    data_source_name: str = Field(alias="dataSourceName")
    """The name of the data source to retrieve log fields for."""

    data_source_type: str = Field(alias="dataSourceType")
    """The type of the data source to retrieve log fields for."""


class GetLogFieldsRequestDict(TypedDict):
    data_source_name: str
    data_source_type: str
