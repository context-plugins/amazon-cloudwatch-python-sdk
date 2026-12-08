from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PutDeliverySourceRequest(SdkBaseModel):
    name: str
    """A name for this delivery source. This name must be unique for all delivery sources in your account."""

    resource_arn: str = Field(alias="resourceArn")
    """The ARN of the Amazon Web Services resource that is generating and sending logs. For example,
    arn:aws:workmail:us-east-1:123456789012:organization/m-1234EXAMPLEabcd1234abcd1234abcd1234 For the
    SECURITY_FINDING_LOGS logType, use a wildcard ARN for the hub resource. For Amazon Web Services Security Hub CSPM,
    use arn:aws:securityhub:us-east-1:111122223333:hub/* and for Amazon Web Services Security Hub, use
    arn:aws:securityhub:us-east-1:111122223333:hubv2/* For the INSIGHTS_QUERY_LOGS log type, use a wildcard log group
    ARN, such as arn:aws:logs:us-east-1:111122223333:log-group:*. Amazon Web Servic"""

    log_type: str = Field(alias="logType")
    """Defines the type of log that the source is sending. For Amazon Web Services Amplify, the valid values are
    ACCESS_LOGS and WAF_LOGS. For Application Load Balancer, the valid values are ALB_ACCESS_LOGS, ALB_CONNECTION_LOGS,
    and ALB_HEALTH_CHECK_LOGS. For Amazon Bedrock AgentCore Gateway, the valid values are APPLICATION_LOGS and TRACES.
    For Amazon Bedrock AgentCore Identity, the valid values are APPLICATION_LOGS and TRACES. For Amazon Bedrock
    AgentCore Memory, the valid values are APPLICATION_LOGS and TRACES. For Amazon Bedrock AgentCore Payments, the valid
    values are APPLICATION_LOGS and TRACES"""

    tags: Optional[dict[str, str]] = UNSET
    """An optional list of key-value pairs to associate with the resource. For more information about tagging, see
    Tagging Amazon Web Services resources"""

    delivery_source_configuration: Optional[dict[str, str]] = Field(default=UNSET, alias="deliverySourceConfiguration")
    """A map of key-value pairs to configure the delivery source. Both keys and values must be between 1 and 255
    characters in length. For example, {"samplingRate": "50"}."""


class PutDeliverySourceRequestDict(TypedDict):
    name: str
    resource_arn: str
    log_type: str
    tags: NotRequired[dict[str, str]]
    delivery_source_configuration: NotRequired[dict[str, str]]
