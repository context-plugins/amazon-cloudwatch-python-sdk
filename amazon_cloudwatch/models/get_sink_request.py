from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetSinkRequest(SdkBaseModel):
    identifier: str = Field(alias="Identifier")
    """The ARN of the sink to retrieve information for."""

    include_tags: Optional[bool] = Field(default=UNSET, alias="IncludeTags")
    """Specifies whether to include the tags associated with the sink in the response. When IncludeTags is set to true
    and the caller has the required permission, oam:ListTagsForResource, the API will return the tags for the specified
    resource. If the caller doesn't have the required permission, oam:ListTagsForResource, the API will raise an
    exception. The default value is false."""


class GetSinkRequestDict(TypedDict):
    identifier: str
    include_tags: NotRequired[bool]
