from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PutSinkPolicyOutput(SdkBaseModel):
    sink_arn: Optional[str] = Field(default=UNSET, alias="SinkArn")
    """The ARN of the sink."""

    sink_id: Optional[str] = Field(default=UNSET, alias="SinkId")
    """The random ID string that Amazon Web Services generated as part of the sink ARN."""

    policy: Optional[str] = Field(default=UNSET, alias="Policy")
    """The policy that you specified."""


class PutSinkPolicyOutputDict(TypedDict):
    sink_arn: NotRequired[str]
    sink_id: NotRequired[str]
    policy: NotRequired[str]
