from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .list_attached_links_item import ListAttachedLinksItem, ListAttachedLinksItemDict


class ListAttachedLinksOutput(SdkBaseModel):
    items: list[ListAttachedLinksItem] = Field(alias="Items")
    """An array of structures that contain the information about the attached links."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use when requesting the next set of links."""


class ListAttachedLinksOutputDict(TypedDict):
    items: list[ListAttachedLinksItemDict]
    next_token: NotRequired[str]
