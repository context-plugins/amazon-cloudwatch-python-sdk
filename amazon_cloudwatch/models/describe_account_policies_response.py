from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account_policy import AccountPolicy, AccountPolicyDict


class DescribeAccountPoliciesResponse(SdkBaseModel):
    account_policies: Optional[list[AccountPolicy]] = Field(default=UNSET, alias="accountPolicies")
    """An array of structures that contain information about the CloudWatch Logs account policies that match the
    specified filters."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to use when requesting the next set of items. The token expires after 24 hours."""


class DescribeAccountPoliciesResponseDict(TypedDict):
    account_policies: NotRequired[list[AccountPolicyDict]]
    next_token: NotRequired[str]
