from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PutResourcePolicyRequest(SdkBaseModel):
    policy_name: Optional[str] = Field(default=UNSET, alias="policyName")
    """Name of the new policy. This parameter is required."""

    policy_document: Optional[str] = Field(default=UNSET, alias="policyDocument")
    """Details of the new policy, including the identity of the principal that is enabled to put logs to this account.
    This is formatted as a JSON string. This parameter is required. The following example creates a resource policy
    enabling the Route 53 service to put DNS query logs in to the specified log group. Replace "logArn" with the ARN of
    your CloudWatch Logs resource, such as a log group or log stream. CloudWatch Logs also supports aws:SourceArn and
    aws:SourceAccount condition context keys. In the example resource policy, you would replace the value of SourceArn
    with the resource making the ca"""

    resource_arn: Optional[str] = Field(default=UNSET, alias="resourceArn")
    """The ARN of the CloudWatch Logs resource to which the resource policy needs to be added or attached. Currently
    only supports LogGroup ARN."""

    expected_revision_id: Optional[str] = Field(default=UNSET, alias="expectedRevisionId")
    """The expected revision ID of the resource policy. Required when resourceArn is provided to prevent concurrent
    modifications. Use null when creating a resource policy for the first time."""


class PutResourcePolicyRequestDict(TypedDict):
    policy_name: NotRequired[str]
    policy_document: NotRequired[str]
    resource_arn: NotRequired[str]
    expected_revision_id: NotRequired[str]
