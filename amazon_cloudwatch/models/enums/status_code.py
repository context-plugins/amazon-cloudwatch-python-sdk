from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusCode(str, Enum):
    """The status of the returned data. Complete indicates that all data points in the requested time range were
    returned. PartialData means that an incomplete set of data points were returned. You can use the NextToken value
    that was returned and repeat your request to get more data points. NextToken is not returned if you are performing a
    math expression. InternalError indicates that an error occurred. Retry your request using NextToken, if present."""

    COMPLETE = "Complete"
    INTERNAL_ERROR = "InternalError"
    PARTIAL_DATA = "PartialData"
    FORBIDDEN = "Forbidden"

    __str__ = str.__str__


StatusCodeOrStr: TypeAlias = Annotated[StatusCode | str, open_enum_validator(StatusCode)]
