from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListLogGroupsForQueryResponse(SdkBaseModel):
    log_group_identifiers: Optional[list[str]] = Field(default=UNSET, alias="logGroupIdentifiers")
    """An array of the names and ARNs of the log groups that were processed in the query."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")


class ListLogGroupsForQueryResponseDict(TypedDict):
    log_group_identifiers: NotRequired[list[str]]
    next_token: NotRequired[str]
