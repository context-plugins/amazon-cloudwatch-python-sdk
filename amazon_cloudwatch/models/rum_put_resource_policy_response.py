from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RumPutResourcePolicyResponse(SdkBaseModel):
    policy_document: Optional[str] = Field(default=UNSET, alias="PolicyDocument")
    """The JSON policy document that you specified."""

    policy_revision_id: Optional[str] = Field(default=UNSET, alias="PolicyRevisionId")
    """The policy revision ID information that you specified."""


class RumPutResourcePolicyResponseDict(TypedDict):
    policy_document: NotRequired[str]
    policy_revision_id: NotRequired[str]
