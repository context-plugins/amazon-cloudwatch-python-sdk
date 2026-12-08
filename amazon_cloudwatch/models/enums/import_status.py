from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ImportStatus(str, Enum):
    """The final status of the import task. This will be set to CANCELLED."""

    IN_PROGRESS = "IN_PROGRESS"
    CANCELLED = "CANCELLED"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"

    __str__ = str.__str__


ImportStatusOrStr: TypeAlias = Annotated[ImportStatus | str, open_enum_validator(ImportStatus)]
