from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PutSyslogConfigurationRequest(SdkBaseModel):
    log_group_identifier: str = Field(alias="logGroupIdentifier")
    """The name or ARN of the log group to associate with the syslog configuration."""

    vpc_endpoint_id: Optional[str] = Field(default=UNSET, alias="vpcEndpointId")
    """The ID of the VPC endpoint to use for syslog ingestion."""


class PutSyslogConfigurationRequestDict(TypedDict):
    log_group_identifier: str
    vpc_endpoint_id: NotRequired[str]
