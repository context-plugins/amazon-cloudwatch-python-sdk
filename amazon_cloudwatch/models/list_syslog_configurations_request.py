from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListSyslogConfigurationsRequest(SdkBaseModel):
    log_group_identifier: Optional[str] = Field(default=UNSET, alias="logGroupIdentifier")
    """The name or ARN of the log group to filter syslog configurations for."""

    vpc_endpoint_id: Optional[str] = Field(default=UNSET, alias="vpcEndpointId")
    """The ID of the VPC endpoint to filter syslog configurations for."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next set of items to return. You received this token from a previous call."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of syslog configurations to return in the response."""


class ListSyslogConfigurationsRequestDict(TypedDict):
    log_group_identifier: NotRequired[str]
    vpc_endpoint_id: NotRequired[str]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
