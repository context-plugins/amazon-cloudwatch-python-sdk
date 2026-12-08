from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_canary_run_status import StateCanaryRunStatusOrStr
from .enums.state_reason_code_canary_run_status import StateReasonCodeCanaryRunStatusOrStr
from .enums.test_result import TestResultOrStr


class CanaryRunStatus(SdkBaseModel):
    state: Optional[StateCanaryRunStatusOrStr] = Field(default=UNSET, alias="State")
    """The current state of the run."""

    state_reason: Optional[str] = Field(default=UNSET, alias="StateReason")
    """If run of the canary failed, this field contains the reason for the error."""

    state_reason_code: Optional[StateReasonCodeCanaryRunStatusOrStr] = Field(default=UNSET, alias="StateReasonCode")
    """If this value is CANARY_FAILURE, either the canary script failed or Synthetics ran into a fatal error when
    running the canary. For example, a canary timeout misconfiguration setting can cause the canary to timeout before
    Synthetics can evaluate its status. If this value is EXECUTION_FAILURE, a non-critical failure occurred such as
    failing to save generated debug artifacts (for example, screenshots or har files). If both types of failures
    occurred, the CANARY_FAILURE takes precedence. To understand the exact error, use the StateReason API."""

    test_result: Optional[TestResultOrStr] = Field(default=UNSET, alias="TestResult")
    """Specifies the status of canary script for this run. When Synthetics tries to determine the status but fails, the
    result is marked as UNKNOWN. For the overall status of canary run, see State."""


class CanaryRunStatusDict(TypedDict):
    state: NotRequired[StateCanaryRunStatusOrStr]
    state_reason: NotRequired[str]
    state_reason_code: NotRequired[StateReasonCodeCanaryRunStatusOrStr]
    test_result: NotRequired[TestResultOrStr]
