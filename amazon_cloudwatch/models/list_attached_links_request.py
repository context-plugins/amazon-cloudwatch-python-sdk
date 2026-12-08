from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListAttachedLinksRequest(SdkBaseModel):
    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """Limits the number of returned links to the specified number."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of items to return. You received this token from a previous call."""

    sink_identifier: str = Field(alias="SinkIdentifier")
    """The ARN of the sink that you want to retrieve links for."""


class ListAttachedLinksRequestDict(TypedDict):
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    sink_identifier: str
