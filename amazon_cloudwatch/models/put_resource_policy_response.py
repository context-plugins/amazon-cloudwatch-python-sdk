from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .resource_policy import ResourcePolicy, ResourcePolicyDict


class PutResourcePolicyResponse(SdkBaseModel):
    resource_policy: Optional[ResourcePolicy] = Field(default=UNSET, alias="resourcePolicy")
    revision_id: Optional[str] = Field(default=UNSET, alias="revisionId")
    """The revision ID of the created or updated resource policy. Only returned for resource-scoped policies."""


class PutResourcePolicyResponseDict(TypedDict):
    resource_policy: NotRequired[ResourcePolicyDict]
    revision_id: NotRequired[str]
