from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateComponentRequest(SdkBaseModel):
    resource_group_name: str = Field(alias="ResourceGroupName")
    """The name of the resource group."""

    component_name: str = Field(alias="ComponentName")
    """The name of the component."""

    new_component_name: Optional[str] = Field(default=UNSET, alias="NewComponentName")
    """The new name of the component."""

    resource_list: Optional[list[str]] = Field(default=UNSET, alias="ResourceList")
    """The list of resource ARNs that belong to the component."""


class UpdateComponentRequestDict(TypedDict):
    resource_group_name: str
    component_name: str
    new_component_name: NotRequired[str]
    resource_list: NotRequired[list[str]]
