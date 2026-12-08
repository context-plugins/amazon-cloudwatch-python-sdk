from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusGetQueryResultsResponse(str, Enum):
    """The status of the most recent running of the query. Possible values are Cancelled, Complete, Failed, Running,
    Scheduled, Timeout, and Unknown. Queries time out after 60 minutes of runtime. To avoid having your queries time
    out, reduce the time range being searched or partition your query into a number of queries."""

    SCHEDULED = "Scheduled"
    RUNNING = "Running"
    COMPLETE = "Complete"
    FAILED = "Failed"
    CANCELLED = "Cancelled"
    TIMEOUT = "Timeout"
    UNKNOWN = "Unknown"

    __str__ = str.__str__


StatusGetQueryResultsResponseOrStr: TypeAlias = Annotated[
    StatusGetQueryResultsResponse | str, open_enum_validator(StatusGetQueryResultsResponse)
]
