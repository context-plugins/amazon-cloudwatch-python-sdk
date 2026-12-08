from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteIndexPolicyRequest(SdkBaseModel):
    log_group_identifier: str = Field(alias="logGroupIdentifier")
    """The log group to delete the index policy for. You can specify either the name or the ARN of the log group."""


class DeleteIndexPolicyRequestDict(TypedDict):
    log_group_identifier: str
