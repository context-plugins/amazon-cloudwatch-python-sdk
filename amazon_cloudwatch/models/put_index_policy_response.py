from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .index_policy import IndexPolicy, IndexPolicyDict


class PutIndexPolicyResponse(SdkBaseModel):
    index_policy: Optional[IndexPolicy] = Field(default=UNSET, alias="indexPolicy")


class PutIndexPolicyResponseDict(TypedDict):
    index_policy: NotRequired[IndexPolicyDict]
