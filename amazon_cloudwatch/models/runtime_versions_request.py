from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RuntimeVersionsRequest(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token that indicates that there is more data available. You can use this token in a subsequent
    DescribeRuntimeVersions operation to retrieve the next set of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """Specify this parameter to limit how many runs are returned each time you use the DescribeRuntimeVersions
    operation. If you omit this parameter, the default of 100 is used."""


class RuntimeVersionsRequestDict(TypedDict):
    next_token: NotRequired[str]
    max_results: NotRequired[int]
