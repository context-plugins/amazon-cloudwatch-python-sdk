from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class QueryLanguageUpdateScheduledQueryRequest(str, Enum):
    """The updated query language for the scheduled query."""

    CWLI = "CWLI"
    SQL = "SQL"
    PPL = "PPL"

    __str__ = str.__str__


QueryLanguageUpdateScheduledQueryRequestOrStr: TypeAlias = Annotated[
    QueryLanguageUpdateScheduledQueryRequest | str, open_enum_validator(QueryLanguageUpdateScheduledQueryRequest)
]
