from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.source_type import SourceTypeOrStr


class SyslogConfiguration(SdkBaseModel):
    log_group_arn: Optional[str] = Field(default=UNSET, alias="logGroupArn")
    """The ARN of the log group associated with this syslog configuration."""

    source_type: Optional[SourceTypeOrStr] = Field(default=UNSET, alias="sourceType")
    """The source type for the syslog configuration."""

    vpc_endpoint_id: Optional[str] = Field(default=UNSET, alias="vpcEndpointId")
    """The ID of the VPC endpoint used for syslog ingestion."""

    created_at: Optional[int] = Field(default=UNSET, alias="createdAt")
    """The time when the syslog configuration was created, expressed as the number of milliseconds after Jan 1, 1970
    00:00:00 UTC."""


class SyslogConfigurationDict(TypedDict):
    log_group_arn: NotRequired[str]
    source_type: NotRequired[SourceTypeOrStr]
    vpc_endpoint_id: NotRequired[str]
    created_at: NotRequired[int]
