from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AppmonitorPolicyRequest(SdkBaseModel):
    policy_document: str = Field(alias="PolicyDocument")
    """The JSON to use as the resource policy. The document can be up to 4 KB in size. For more information about the
    contents and syntax for this policy, see Using resource-based policies with CloudWatch RUM."""

    policy_revision_id: Optional[str] = Field(default=UNSET, alias="PolicyRevisionId")
    """A string value that you can use to conditionally update your policy. You can provide the revision ID of your
    existing policy to make mutating requests against that policy. When you assign a policy revision ID, then later
    requests about that policy will be rejected with an InvalidPolicyRevisionIdException error if they don't provide the
    correct current revision ID."""


class AppmonitorPolicyRequestDict(TypedDict):
    policy_document: str
    policy_revision_id: NotRequired[str]
