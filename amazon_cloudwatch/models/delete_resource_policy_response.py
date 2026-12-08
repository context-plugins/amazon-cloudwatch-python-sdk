from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteResourcePolicyResponse(SdkBaseModel):
    policy_revision_id: Optional[str] = Field(default=UNSET, alias="PolicyRevisionId")
    """The revision ID of the policy that was removed, if it had one."""


class DeleteResourcePolicyResponseDict(TypedDict):
    policy_revision_id: NotRequired[str]
