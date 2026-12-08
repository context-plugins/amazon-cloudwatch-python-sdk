from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.policy_type_delete_account_policy_request import PolicyTypeDeleteAccountPolicyRequestOrStr


class DeleteAccountPolicyRequest(SdkBaseModel):
    policy_name: str = Field(alias="policyName")
    """The name of the policy to delete."""

    policy_type: PolicyTypeDeleteAccountPolicyRequestOrStr = Field(alias="policyType")
    """The type of policy to delete."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="dryRun")
    """Specifies whether to preview the impact of deleting the policy without deleting it. If you specify true,
    CloudWatch Logs does not delete the policy and returns the estimated impact in dryRunResult. The default is false.
    Specifying dryRun is valid only when you specify RETENTION_POLICY for policyType. Only one dry run can be in
    progress for an account at a time."""


class DeleteAccountPolicyRequestDict(TypedDict):
    policy_name: str
    policy_type: PolicyTypeDeleteAccountPolicyRequestOrStr
    dry_run: NotRequired[bool]
