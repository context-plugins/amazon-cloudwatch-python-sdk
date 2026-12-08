from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .application_component import ApplicationComponent, ApplicationComponentDict


class DescribeComponentResponse(SdkBaseModel):
    application_component: Optional[ApplicationComponent] = Field(default=UNSET, alias="ApplicationComponent")
    resource_list: Optional[list[str]] = Field(default=UNSET, alias="ResourceList")
    """The list of resource ARNs that belong to the component."""


class DescribeComponentResponseDict(TypedDict):
    application_component: NotRequired[ApplicationComponentDict]
    resource_list: NotRequired[list[str]]
