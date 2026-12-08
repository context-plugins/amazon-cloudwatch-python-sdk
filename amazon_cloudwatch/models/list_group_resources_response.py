from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListGroupResourcesResponse(SdkBaseModel):
    resources: Optional[list[str]] = Field(default=UNSET, alias="Resources")
    """An array of ARNs. These ARNs are for the canaries that are associated with the group."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token that indicates that there is more data available. You can use this token in a subsequent
    ListGroupResources operation to retrieve the next set of results."""


class ListGroupResourcesResponseDict(TypedDict):
    resources: NotRequired[list[str]]
    next_token: NotRequired[str]
