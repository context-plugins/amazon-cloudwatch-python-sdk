from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .resource_policy import ResourcePolicy, ResourcePolicyDict


class DescribeResourcePoliciesResponse(SdkBaseModel):
    resource_policies: Optional[list[ResourcePolicy]] = Field(default=UNSET, alias="resourcePolicies")
    """The resource policies that exist in this account."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")


class DescribeResourcePoliciesResponseDict(TypedDict):
    resource_policies: NotRequired[list[ResourcePolicyDict]]
    next_token: NotRequired[str]
