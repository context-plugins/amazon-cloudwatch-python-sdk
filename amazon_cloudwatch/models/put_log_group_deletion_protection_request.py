from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PutLogGroupDeletionProtectionRequest(SdkBaseModel):
    log_group_identifier: str = Field(alias="logGroupIdentifier")
    r"""The name or ARN of the log group. Type: String Length Constraints: Minimum length of 1. Maximum length of 512.
    Pattern: [\.\-_/#A-Za-z0-9]+ Required: Yes"""

    deletion_protection_enabled: bool = Field(alias="deletionProtectionEnabled")
    """Whether to enable deletion protection. Type: Boolean Required: Yes"""


class PutLogGroupDeletionProtectionRequestDict(TypedDict):
    log_group_identifier: str
    deletion_protection_enabled: bool
