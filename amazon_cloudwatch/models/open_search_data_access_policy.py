from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .open_search_resource_status import OpenSearchResourceStatus, OpenSearchResourceStatusDict


class OpenSearchDataAccessPolicy(SdkBaseModel):
    policy_name: Optional[str] = Field(default=UNSET, alias="policyName")
    """The name of the data access policy."""

    status: Optional[OpenSearchResourceStatus] = UNSET


class OpenSearchDataAccessPolicyDict(TypedDict):
    policy_name: NotRequired[str]
    status: NotRequired[OpenSearchResourceStatusDict]
