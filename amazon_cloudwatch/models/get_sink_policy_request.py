from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetSinkPolicyRequest(SdkBaseModel):
    sink_identifier: str = Field(alias="SinkIdentifier")
    """The ARN of the sink to retrieve the policy of."""


class GetSinkPolicyRequestDict(TypedDict):
    sink_identifier: str
