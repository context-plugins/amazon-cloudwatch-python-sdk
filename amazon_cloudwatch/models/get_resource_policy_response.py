from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetResourcePolicyResponse(SdkBaseModel):
    policy_document: Optional[str] = Field(default=UNSET, alias="PolicyDocument")
    """The JSON policy document that you requested."""

    policy_revision_id: Optional[str] = Field(default=UNSET, alias="PolicyRevisionId")
    """The revision ID information for this version of the policy document that you requested."""


class GetResourcePolicyResponseDict(TypedDict):
    policy_document: NotRequired[str]
    policy_revision_id: NotRequired[str]
