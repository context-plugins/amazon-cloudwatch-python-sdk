from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Source(str, Enum):
    """This field indicates whether this is an account-level index policy or an index policy that applies only to a
    single log group."""

    ACCOUNT = "ACCOUNT"
    LOG_GROUP = "LOG_GROUP"

    __str__ = str.__str__


SourceOrStr: TypeAlias = Annotated[Source | str, open_enum_validator(Source)]
