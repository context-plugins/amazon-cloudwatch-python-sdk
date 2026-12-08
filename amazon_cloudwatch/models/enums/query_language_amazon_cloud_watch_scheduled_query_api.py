from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class QueryLanguageAmazonCloudWatchScheduledQueryApi(str, Enum):
    """The query language to use for the scheduled query. Valid values are CWLI, PPL, and SQL."""

    CWLI = "CWLI"
    SQL = "SQL"
    PPL = "PPL"

    __str__ = str.__str__


QueryLanguageAmazonCloudWatchScheduledQueryApiOrStr: TypeAlias = Annotated[
    QueryLanguageAmazonCloudWatchScheduledQueryApi | str,
    open_enum_validator(QueryLanguageAmazonCloudWatchScheduledQueryApi),
]
