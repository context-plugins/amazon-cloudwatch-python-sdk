from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class QueryLanguageUpdateScheduledQueryResponse(str, Enum):
    """The query language of the updated scheduled query."""

    CWLI = "CWLI"
    SQL = "SQL"
    PPL = "PPL"

    __str__ = str.__str__


QueryLanguageUpdateScheduledQueryResponseOrStr: TypeAlias = Annotated[
    QueryLanguageUpdateScheduledQueryResponse | str, open_enum_validator(QueryLanguageUpdateScheduledQueryResponse)
]
