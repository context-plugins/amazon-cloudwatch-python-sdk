from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .index_policy import IndexPolicy, IndexPolicyDict


class DescribeIndexPoliciesResponse(SdkBaseModel):
    index_policies: Optional[list[IndexPolicy]] = Field(default=UNSET, alias="indexPolicies")
    """An array containing the field index policies."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")


class DescribeIndexPoliciesResponseDict(TypedDict):
    index_policies: NotRequired[list[IndexPolicyDict]]
    next_token: NotRequired[str]
