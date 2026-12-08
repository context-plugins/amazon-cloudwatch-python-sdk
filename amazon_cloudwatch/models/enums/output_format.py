from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OutputFormat(str, Enum):
    """The format of the logs that are sent to this delivery destination."""

    JSON = "json"
    PLAIN = "plain"
    W3C = "w3c"
    RAW = "raw"
    PARQUET = "parquet"

    __str__ = str.__str__


OutputFormatOrStr: TypeAlias = Annotated[OutputFormat | str, open_enum_validator(OutputFormat)]
