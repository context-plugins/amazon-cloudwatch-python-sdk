from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.policy_scope import PolicyScopeOrStr


class DescribeResourcePoliciesRequest(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    limit: Optional[int] = UNSET
    """The maximum number of resource policies to be displayed with one call of this API."""

    resource_arn: Optional[str] = Field(default=UNSET, alias="resourceArn")
    """The ARN of the CloudWatch Logs resource for which to query the resource policy."""

    policy_scope: Optional[PolicyScopeOrStr] = Field(default=UNSET, alias="policyScope")
    """Specifies the scope of the resource policy. Valid values are ACCOUNT or RESOURCE. When not specified, defaults to
    ACCOUNT."""


class DescribeResourcePoliciesRequestDict(TypedDict):
    next_token: NotRequired[str]
    limit: NotRequired[int]
    resource_arn: NotRequired[str]
    policy_scope: NotRequired[PolicyScopeOrStr]
