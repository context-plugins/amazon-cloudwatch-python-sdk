from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StorageTierPutStorageTierPolicyRequest(str, Enum):
    """The storage tier to set for the account. Use INTELLIGENT_TIERING to automatically optimize storage costs by
    moving log data to the appropriate tier based on access frequency."""

    STANDARD = "STANDARD"
    INTELLIGENT_TIERING = "INTELLIGENT_TIERING"

    __str__ = str.__str__


StorageTierPutStorageTierPolicyRequestOrStr: TypeAlias = Annotated[
    StorageTierPutStorageTierPolicyRequest | str, open_enum_validator(StorageTierPutStorageTierPolicyRequest)
]
