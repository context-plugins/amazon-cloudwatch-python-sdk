from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListSinksRequest(SdkBaseModel):
    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """Limits the number of returned links to the specified number."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of items to return. You received this token from a previous call."""


class ListSinksRequestDict(TypedDict):
    max_results: NotRequired[int]
    next_token: NotRequired[str]
