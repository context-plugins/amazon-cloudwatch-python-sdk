from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PutDataProtectionPolicyRequest(SdkBaseModel):
    log_group_identifier: str = Field(alias="logGroupIdentifier")
    """Specify either the log group name or log group ARN."""

    policy_document: str = Field(alias="policyDocument")
    """Specify the data protection policy, in JSON. This policy must include two JSON blocks: The first block must
    include both a DataIdentifer array and an Operation property with an Audit action. The DataIdentifer array lists the
    types of sensitive data that you want to mask. For more information about the available options, see Types of data
    that you can mask. The Operation property with an Audit action is required to find the sensitive data terms. This
    Audit action must contain a FindingsDestination object. You can optionally use that FindingsDestination object to
    list one or more destinations to"""


class PutDataProtectionPolicyRequestDict(TypedDict):
    log_group_identifier: str
    policy_document: str
