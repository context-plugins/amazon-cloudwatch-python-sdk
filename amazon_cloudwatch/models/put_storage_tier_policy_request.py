from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.storage_tier_put_storage_tier_policy_request import StorageTierPutStorageTierPolicyRequestOrStr


class PutStorageTierPolicyRequest(SdkBaseModel):
    storage_tier: StorageTierPutStorageTierPolicyRequestOrStr = Field(alias="storageTier")
    """The storage tier to set for the account. Use INTELLIGENT_TIERING to automatically optimize storage costs by
    moving log data to the appropriate tier based on access frequency."""


class PutStorageTierPolicyRequestDict(TypedDict):
    storage_tier: StorageTierPutStorageTierPolicyRequestOrStr
