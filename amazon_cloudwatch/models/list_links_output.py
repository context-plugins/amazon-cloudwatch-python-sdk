from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .list_links_item import ListLinksItem, ListLinksItemDict


class ListLinksOutput(SdkBaseModel):
    items: list[ListLinksItem] = Field(alias="Items")
    """An array of structures that contain the information about the returned links."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use when requesting the next set of links."""


class ListLinksOutputDict(TypedDict):
    items: list[ListLinksItemDict]
    next_token: NotRequired[str]
