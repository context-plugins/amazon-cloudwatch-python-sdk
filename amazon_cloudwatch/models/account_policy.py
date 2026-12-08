from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.policy_type import PolicyTypeOrStr
from .enums.scope import ScopeOrStr


class AccountPolicy(SdkBaseModel):
    policy_name: Optional[str] = Field(default=UNSET, alias="policyName")
    """The name of the account policy."""

    policy_document: Optional[str] = Field(default=UNSET, alias="policyDocument")
    """The policy document for this account policy. The JSON specified in policyDocument can be up to 30,720
    characters."""

    last_updated_time: Optional[int] = Field(default=UNSET, alias="lastUpdatedTime")
    """The date and time that this policy was most recently updated."""

    policy_type: Optional[PolicyTypeOrStr] = Field(default=UNSET, alias="policyType")
    """The type of policy for this account policy."""

    scope: Optional[ScopeOrStr] = UNSET
    """The scope of the account policy."""

    selection_criteria: Optional[str] = Field(default=UNSET, alias="selectionCriteria")
    """The log group selection criteria that is used for this policy."""

    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The Amazon Web Services account ID that the policy applies to."""


class AccountPolicyDict(TypedDict):
    policy_name: NotRequired[str]
    policy_document: NotRequired[str]
    last_updated_time: NotRequired[int]
    policy_type: NotRequired[PolicyTypeOrStr]
    scope: NotRequired[ScopeOrStr]
    selection_criteria: NotRequired[str]
    account_id: NotRequired[str]
