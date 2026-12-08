from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetDataProtectionPolicyRequest(SdkBaseModel):
    log_group_identifier: str = Field(alias="logGroupIdentifier")
    """The name or ARN of the log group that contains the data protection policy that you want to see."""


class GetDataProtectionPolicyRequestDict(TypedDict):
    log_group_identifier: str
