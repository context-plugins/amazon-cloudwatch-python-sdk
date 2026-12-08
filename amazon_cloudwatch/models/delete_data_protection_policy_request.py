from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteDataProtectionPolicyRequest(SdkBaseModel):
    log_group_identifier: str = Field(alias="logGroupIdentifier")
    """The name or ARN of the log group that you want to delete the data protection policy for."""


class DeleteDataProtectionPolicyRequestDict(TypedDict):
    log_group_identifier: str
