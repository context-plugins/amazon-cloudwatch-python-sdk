from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account_policy import AccountPolicy, AccountPolicyDict
from .dry_run_result import DryRunResult, DryRunResultDict


class PutAccountPolicyResponse(SdkBaseModel):
    account_policy: Optional[AccountPolicy] = Field(default=UNSET, alias="accountPolicy")
    dry_run_result: Optional[DryRunResult] = Field(default=UNSET, alias="dryRunResult")


class PutAccountPolicyResponseDict(TypedDict):
    account_policy: NotRequired[AccountPolicyDict]
    dry_run_result: NotRequired[DryRunResultDict]
