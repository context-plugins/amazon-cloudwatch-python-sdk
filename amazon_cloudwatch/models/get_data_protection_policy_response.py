from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetDataProtectionPolicyResponse(SdkBaseModel):
    log_group_identifier: Optional[str] = Field(default=UNSET, alias="logGroupIdentifier")
    """The log group name or ARN that you specified in your request."""

    policy_document: Optional[str] = Field(default=UNSET, alias="policyDocument")
    """The data protection policy document for this log group."""

    last_updated_time: Optional[int] = Field(default=UNSET, alias="lastUpdatedTime")
    """The date and time that this policy was most recently updated."""


class GetDataProtectionPolicyResponseDict(TypedDict):
    log_group_identifier: NotRequired[str]
    policy_document: NotRequired[str]
    last_updated_time: NotRequired[int]
