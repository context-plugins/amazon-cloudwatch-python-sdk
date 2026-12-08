from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.storage_tier_put_storage_tier_policy_response import StorageTierPutStorageTierPolicyResponseOrStr


class PutStorageTierPolicyResponse(SdkBaseModel):
    storage_tier: Optional[StorageTierPutStorageTierPolicyResponseOrStr] = Field(default=UNSET, alias="storageTier")
    """The storage tier for the account."""

    last_updated_time: Optional[int] = Field(default=UNSET, alias="lastUpdatedTime")
    """The time when the storage tier policy was last updated, expressed as the number of milliseconds after January 1,
    1970 00:00:00 UTC."""


class PutStorageTierPolicyResponseDict(TypedDict):
    storage_tier: NotRequired[StorageTierPutStorageTierPolicyResponseOrStr]
    last_updated_time: NotRequired[int]
