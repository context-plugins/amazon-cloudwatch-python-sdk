from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteSyslogConfigurationRequest(SdkBaseModel):
    log_group_identifier: str = Field(alias="logGroupIdentifier")
    """The name or ARN of the log group to remove the syslog configuration from."""

    vpc_endpoint_id: Optional[str] = Field(default=UNSET, alias="vpcEndpointId")
    """The ID of the VPC endpoint associated with the syslog configuration to delete."""


class DeleteSyslogConfigurationRequestDict(TypedDict):
    log_group_identifier: str
    vpc_endpoint_id: NotRequired[str]
