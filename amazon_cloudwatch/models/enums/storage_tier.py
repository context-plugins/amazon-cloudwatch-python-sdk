from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StorageTier(str, Enum):
    """The current storage tier for the account."""

    STANDARD = "STANDARD"
    INTELLIGENT_TIERING = "INTELLIGENT_TIERING"

    __str__ = str.__str__


StorageTierOrStr: TypeAlias = Annotated[StorageTier | str, open_enum_validator(StorageTier)]
