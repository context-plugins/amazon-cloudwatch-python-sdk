from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class QueryLanguagePutQueryDefinitionRequest(str, Enum):
    """Specify the query language to use for this query. The options are Logs Insights QL, OpenSearch PPL, and
    OpenSearch SQL. For more information about the query languages that CloudWatch Logs supports, see Supported query
    languages."""

    CWLI = "CWLI"
    SQL = "SQL"
    PPL = "PPL"

    __str__ = str.__str__


QueryLanguagePutQueryDefinitionRequestOrStr: TypeAlias = Annotated[
    QueryLanguagePutQueryDefinitionRequest | str, open_enum_validator(QueryLanguagePutQueryDefinitionRequest)
]
