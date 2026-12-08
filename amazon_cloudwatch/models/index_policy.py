from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.source import SourceOrStr


class IndexPolicy(SdkBaseModel):
    log_group_identifier: Optional[str] = Field(default=UNSET, alias="logGroupIdentifier")
    """The ARN of the log group that this index policy applies to."""

    last_update_time: Optional[int] = Field(default=UNSET, alias="lastUpdateTime")
    """The date and time that this index policy was most recently updated."""

    policy_document: Optional[str] = Field(default=UNSET, alias="policyDocument")
    """The policy document for this index policy, in JSON format."""

    policy_name: Optional[str] = Field(default=UNSET, alias="policyName")
    """The name of this policy. Responses about log group-level field index policies don't have this field, because
    those policies don't have names."""

    source: Optional[SourceOrStr] = UNSET
    """This field indicates whether this is an account-level index policy or an index policy that applies only to a
    single log group."""


class IndexPolicyDict(TypedDict):
    log_group_identifier: NotRequired[str]
    last_update_time: NotRequired[int]
    policy_document: NotRequired[str]
    policy_name: NotRequired[str]
    source: NotRequired[SourceOrStr]
