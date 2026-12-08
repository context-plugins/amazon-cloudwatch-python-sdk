from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .s3_table_integration_source import S3TableIntegrationSource, S3TableIntegrationSourceDict


class ListSourcesForS3TableIntegrationResponse(SdkBaseModel):
    sources: Optional[list[S3TableIntegrationSource]] = UNSET
    """The list of data source associations for the specified S3 Table Integration."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")


class ListSourcesForS3TableIntegrationResponseDict(TypedDict):
    sources: NotRequired[list[S3TableIntegrationSourceDict]]
    next_token: NotRequired[str]
