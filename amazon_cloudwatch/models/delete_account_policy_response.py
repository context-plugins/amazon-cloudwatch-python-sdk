from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .dry_run_result import DryRunResult, DryRunResultDict


class DeleteAccountPolicyResponse(SdkBaseModel):
    dry_run_result: Optional[DryRunResult] = Field(default=UNSET, alias="dryRunResult")


class DeleteAccountPolicyResponseDict(TypedDict):
    dry_run_result: NotRequired[DryRunResultDict]
