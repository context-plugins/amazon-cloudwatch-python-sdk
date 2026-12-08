from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AllowedOutputFormat(str, Enum):
    JSON = "json"
    PLAIN = "plain"
    W3C = "w3c"
    RAW = "raw"
    PARQUET = "parquet"

    __str__ = str.__str__


AllowedOutputFormatOrStr: TypeAlias = Annotated[AllowedOutputFormat | str, open_enum_validator(AllowedOutputFormat)]
