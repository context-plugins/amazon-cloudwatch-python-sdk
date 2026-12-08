from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.resource_type import ResourceTypeOrStr
from .link_configuration import LinkConfiguration, LinkConfigurationDict


class UpdateLinkRequest(SdkBaseModel):
    identifier: str = Field(alias="Identifier")
    """The ARN of the link that you want to update."""

    resource_types: list[ResourceTypeOrStr] = Field(alias="ResourceTypes")
    """An array of strings that define which types of data that the source account will send to the monitoring account.
    Your input here replaces the current set of data types that are shared."""

    link_configuration: Optional[LinkConfiguration] = Field(default=UNSET, alias="LinkConfiguration")
    include_tags: Optional[bool] = Field(default=UNSET, alias="IncludeTags")
    """Specifies whether to include the tags associated with the link in the response after the update operation. When
    IncludeTags is set to true and the caller has the required permission, oam:ListTagsForResource, the API will return
    the tags for the specified resource. If the caller doesn't have the required permission, oam:ListTagsForResource,
    the API will raise an exception. The default value is false."""


class UpdateLinkRequestDict(TypedDict):
    identifier: str
    resource_types: list[ResourceTypeOrStr]
    link_configuration: NotRequired[LinkConfigurationDict]
    include_tags: NotRequired[bool]
