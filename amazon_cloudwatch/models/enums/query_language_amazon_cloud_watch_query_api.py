from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class QueryLanguageAmazonCloudWatchQueryApi(str, Enum):
    """Limits the returned queries to only the queries that use the specified query language."""

    CWLI = "CWLI"
    SQL = "SQL"
    PPL = "PPL"

    __str__ = str.__str__


QueryLanguageAmazonCloudWatchQueryApiOrStr: TypeAlias = Annotated[
    QueryLanguageAmazonCloudWatchQueryApi | str, open_enum_validator(QueryLanguageAmazonCloudWatchQueryApi)
]
