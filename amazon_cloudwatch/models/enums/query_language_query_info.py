from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class QueryLanguageQueryInfo(str, Enum):
    """The query language used for this query. For more information about the query languages that CloudWatch Logs
    supports, see Supported query languages."""

    CWLI = "CWLI"
    SQL = "SQL"
    PPL = "PPL"

    __str__ = str.__str__


QueryLanguageQueryInfoOrStr: TypeAlias = Annotated[
    QueryLanguageQueryInfo | str, open_enum_validator(QueryLanguageQueryInfo)
]
