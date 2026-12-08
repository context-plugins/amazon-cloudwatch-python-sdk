from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .data_source import DataSource, DataSourceDict


class AssociateSourceToS3TableIntegrationRequest(SdkBaseModel):
    integration_arn: str = Field(alias="integrationArn")
    """The Amazon Resource Name (ARN) of the S3 Table Integration to associate the data source with."""

    data_source: DataSource = Field(alias="dataSource")


class AssociateSourceToS3TableIntegrationRequestDict(TypedDict):
    integration_arn: str
    data_source: DataSourceDict
