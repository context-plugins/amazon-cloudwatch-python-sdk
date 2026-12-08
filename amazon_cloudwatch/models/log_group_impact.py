from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LogGroupImpact(SdkBaseModel):
    log_group_name: Optional[str] = Field(default=UNSET, alias="logGroupName")
    """The name of the log group."""

    current_retention: Optional[str] = Field(default=UNSET, alias="currentRetention")
    """The current effective retention period of the log group, in days. A value of NEVER_EXPIRE indicates that log
    events in the log group never expire."""

    proposed_retention: Optional[str] = Field(default=UNSET, alias="proposedRetention")
    """The effective retention period of the log group, in days, after the change. A value of NEVER_EXPIRE indicates
    that log events in the log group would never expire."""

    stored_bytes: Optional[int] = Field(default=UNSET, alias="storedBytes")
    """The number of bytes stored in the log group."""


class LogGroupImpactDict(TypedDict):
    log_group_name: NotRequired[str]
    current_retention: NotRequired[str]
    proposed_retention: NotRequired[str]
    stored_bytes: NotRequired[int]
