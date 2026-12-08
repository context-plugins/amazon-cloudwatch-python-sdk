from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GroupsRequest(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token that indicates that there is more data available. You can use this token in a subsequent operation to
    retrieve the next set of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """Specify this parameter to limit how many groups are returned each time you use the ListGroups operation. If you
    omit this parameter, the default of 20 is used."""


class GroupsRequestDict(TypedDict):
    next_token: NotRequired[str]
    max_results: NotRequired[int]
