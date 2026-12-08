from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PutSinkPolicyRequest(SdkBaseModel):
    sink_identifier: str = Field(alias="SinkIdentifier")
    """The ARN of the sink to attach this policy to."""

    policy: str = Field(alias="Policy")
    """The JSON policy to use. If you are updating an existing policy, the entire existing policy is replaced by what
    you specify here. The policy must be in JSON string format with quotation marks escaped and no newlines. For
    examples of different types of policies, see the Examples section on this page."""


class PutSinkPolicyRequestDict(TypedDict):
    sink_identifier: str
    policy: str
