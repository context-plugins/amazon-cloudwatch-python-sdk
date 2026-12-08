from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .list_sinks_item import ListSinksItem, ListSinksItemDict


class ListSinksOutput(SdkBaseModel):
    items: list[ListSinksItem] = Field(alias="Items")
    """An array of structures that contain the information about the returned sinks."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use when requesting the next set of sinks."""


class ListSinksOutputDict(TypedDict):
    items: list[ListSinksItemDict]
    next_token: NotRequired[str]
