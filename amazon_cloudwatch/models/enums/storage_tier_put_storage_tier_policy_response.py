from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StorageTierPutStorageTierPolicyResponse(str, Enum):
    """The storage tier for the account."""

    STANDARD = "STANDARD"
    INTELLIGENT_TIERING = "INTELLIGENT_TIERING"

    __str__ = str.__str__


StorageTierPutStorageTierPolicyResponseOrStr: TypeAlias = Annotated[
    StorageTierPutStorageTierPolicyResponse | str, open_enum_validator(StorageTierPutStorageTierPolicyResponse)
]
