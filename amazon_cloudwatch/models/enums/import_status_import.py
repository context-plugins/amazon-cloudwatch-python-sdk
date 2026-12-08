from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ImportStatusImport(str, Enum):
    """The current status of the import task. Valid values are IN_PROGRESS, CANCELLED, COMPLETED and FAILED."""

    IN_PROGRESS = "IN_PROGRESS"
    CANCELLED = "CANCELLED"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"

    __str__ = str.__str__


ImportStatusImportOrStr: TypeAlias = Annotated[ImportStatusImport | str, open_enum_validator(ImportStatusImport)]
