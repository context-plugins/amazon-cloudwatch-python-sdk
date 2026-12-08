from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.policy_type_describe_account_policies_request import PolicyTypeDescribeAccountPoliciesRequestOrStr


class DescribeAccountPoliciesRequest(SdkBaseModel):
    policy_type: PolicyTypeDescribeAccountPoliciesRequestOrStr = Field(alias="policyType")
    """Use this parameter to limit the returned policies to only the policies that match the policy type that you
    specify."""

    policy_name: Optional[str] = Field(default=UNSET, alias="policyName")
    """Use this parameter to limit the returned policies to only the policy with the name that you specify."""

    account_identifiers: Optional[list[str]] = Field(default=UNSET, alias="accountIdentifiers")
    """If you are using an account that is set up as a monitoring account for CloudWatch unified cross-account
    observability, you can use this to specify the account ID of a source account. If you do, the operation returns the
    account policy for the specified account. Currently, you can specify only one account ID in this parameter. If you
    omit this parameter, only the policy in the current account is returned."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next set of items to return. (You received this token from a previous call.)"""


class DescribeAccountPoliciesRequestDict(TypedDict):
    policy_type: PolicyTypeDescribeAccountPoliciesRequestOrStr
    policy_name: NotRequired[str]
    account_identifiers: NotRequired[list[str]]
    next_token: NotRequired[str]
