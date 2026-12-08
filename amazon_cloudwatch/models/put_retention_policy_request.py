from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PutRetentionPolicyRequest(SdkBaseModel):
    log_group_name: str = Field(alias="logGroupName")
    """The name of the log group."""

    retention_in_days: int = Field(alias="retentionInDays")


class PutRetentionPolicyRequestDict(TypedDict):
    log_group_name: str
    retention_in_days: int
