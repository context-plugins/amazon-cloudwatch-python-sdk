from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class S3TablesIntegration(SdkBaseModel):
    datasource_name: Optional[str] = Field(default=UNSET, alias="datasourceName")
    """The name of the S3 Tables datasource."""

    datasource_type: Optional[str] = Field(default=UNSET, alias="datasourceType")
    """The type of the S3 Tables datasource."""


class S3TablesIntegrationDict(TypedDict):
    datasource_name: NotRequired[str]
    datasource_type: NotRequired[str]
