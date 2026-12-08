from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SuppressionState(str, Enum):
    """You can specify this parameter if you want to the operation to return only anomalies that are currently either
    suppressed or unsuppressed."""

    SUPPRESSED = "SUPPRESSED"
    UNSUPPRESSED = "UNSUPPRESSED"

    __str__ = str.__str__


SuppressionStateOrStr: TypeAlias = Annotated[SuppressionState | str, open_enum_validator(SuppressionState)]
