from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class QueryLanguageGetScheduledQueryResponse(str, Enum):
    """The query language used by the scheduled query."""

    CWLI = "CWLI"
    SQL = "SQL"
    PPL = "PPL"

    __str__ = str.__str__


QueryLanguageGetScheduledQueryResponseOrStr: TypeAlias = Annotated[
    QueryLanguageGetScheduledQueryResponse | str, open_enum_validator(QueryLanguageGetScheduledQueryResponse)
]
