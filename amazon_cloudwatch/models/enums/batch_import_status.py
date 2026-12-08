from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BatchImportStatus(str, Enum):
    IN_PROGRESS = "IN_PROGRESS"
    CANCELLED = "CANCELLED"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"

    __str__ = str.__str__


BatchImportStatusOrStr: TypeAlias = Annotated[BatchImportStatus | str, open_enum_validator(BatchImportStatus)]
