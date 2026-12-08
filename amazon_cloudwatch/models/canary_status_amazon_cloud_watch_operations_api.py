from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_canary_status import StateCanaryStatusOrStr
from .enums.state_reason_code import StateReasonCodeOrStr


class CanaryStatusAmazonCloudWatchOperationsApi(SdkBaseModel):
    state: Optional[StateCanaryStatusOrStr] = Field(default=UNSET, alias="State")
    """The current state of the canary."""

    state_reason: Optional[str] = Field(default=UNSET, alias="StateReason")
    """If the canary creation or update failed, this field provides details on the failure."""

    state_reason_code: Optional[StateReasonCodeOrStr] = Field(default=UNSET, alias="StateReasonCode")
    """If the canary creation or update failed, this field displays the reason code."""


class CanaryStatusAmazonCloudWatchOperationsApiDict(TypedDict):
    state: NotRequired[StateCanaryStatusOrStr]
    state_reason: NotRequired[str]
    state_reason_code: NotRequired[StateReasonCodeOrStr]
