from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteResourcePolicyRequest(SdkBaseModel):
    policy_name: Optional[str] = Field(default=UNSET, alias="policyName")
    """The name of the policy to be revoked. This parameter is required."""

    resource_arn: Optional[str] = Field(default=UNSET, alias="resourceArn")
    """The ARN of the CloudWatch Logs resource for which the resource policy needs to be deleted"""

    expected_revision_id: Optional[str] = Field(default=UNSET, alias="expectedRevisionId")
    """The expected revision ID of the resource policy. Required when deleting a resource-scoped policy to prevent
    concurrent modifications."""


class DeleteResourcePolicyRequestDict(TypedDict):
    policy_name: NotRequired[str]
    resource_arn: NotRequired[str]
    expected_revision_id: NotRequired[str]
