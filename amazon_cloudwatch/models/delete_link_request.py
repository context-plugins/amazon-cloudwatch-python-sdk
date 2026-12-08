from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteLinkRequest(SdkBaseModel):
    identifier: str = Field(alias="Identifier")
    """The ARN of the link to delete."""


class DeleteLinkRequestDict(TypedDict):
    identifier: str
