from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lookup_table_configuration import LookupTableConfiguration, LookupTableConfigurationDict
from .s3_configuration import S3Configuration, S3ConfigurationDict


class DestinationConfiguration(SdkBaseModel):
    s3_configuration: Optional[S3Configuration] = Field(default=UNSET, alias="s3Configuration")
    lookup_table_configuration: Optional[LookupTableConfiguration] = Field(
        default=UNSET, alias="lookupTableConfiguration"
    )


class DestinationConfigurationDict(TypedDict):
    s3_configuration: NotRequired[S3ConfigurationDict]
    lookup_table_configuration: NotRequired[LookupTableConfigurationDict]
