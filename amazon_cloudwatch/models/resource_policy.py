from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.policy_scope_resource_policy import PolicyScopeResourcePolicyOrStr


class ResourcePolicy(SdkBaseModel):
    policy_name: Optional[str] = Field(default=UNSET, alias="policyName")
    """The name of the resource policy."""

    policy_document: Optional[str] = Field(default=UNSET, alias="policyDocument")
    """The details of the policy."""

    last_updated_time: Optional[int] = Field(default=UNSET, alias="lastUpdatedTime")
    """Timestamp showing when this policy was last updated, expressed as the number of milliseconds after Jan 1, 1970
    00:00:00 UTC."""

    policy_scope: Optional[PolicyScopeResourcePolicyOrStr] = Field(default=UNSET, alias="policyScope")
    """Specifies scope of the resource policy. Valid values are ACCOUNT or RESOURCE."""

    resource_arn: Optional[str] = Field(default=UNSET, alias="resourceArn")
    """The ARN of the CloudWatch Logs resource to which the resource policy is attached. Only populated for
    resource-scoped policies."""

    revision_id: Optional[str] = Field(default=UNSET, alias="revisionId")
    """The revision ID of the resource policy. Only populated for resource-scoped policies."""


class ResourcePolicyDict(TypedDict):
    policy_name: NotRequired[str]
    policy_document: NotRequired[str]
    last_updated_time: NotRequired[int]
    policy_scope: NotRequired[PolicyScopeResourcePolicyOrStr]
    resource_arn: NotRequired[str]
    revision_id: NotRequired[str]
