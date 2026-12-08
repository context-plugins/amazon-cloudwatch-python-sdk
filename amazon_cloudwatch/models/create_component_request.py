from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateComponentRequest(SdkBaseModel):
    resource_group_name: str = Field(alias="ResourceGroupName")
    """The name of the resource group."""

    component_name: str = Field(alias="ComponentName")
    """The name of the component."""

    resource_list: list[str] = Field(alias="ResourceList")
    """The list of resource ARNs that belong to the component."""


class CreateComponentRequestDict(TypedDict):
    resource_group_name: str
    component_name: str
    resource_list: list[str]
