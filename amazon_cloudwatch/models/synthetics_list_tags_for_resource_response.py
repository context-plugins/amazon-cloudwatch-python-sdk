from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SyntheticsListTagsForResourceResponse(SdkBaseModel):
    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The list of tag keys and values associated with the resource that you specified."""


class SyntheticsListTagsForResourceResponseDict(TypedDict):
    tags: NotRequired[dict[str, str]]
