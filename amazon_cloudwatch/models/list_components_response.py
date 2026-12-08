from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .application_component import ApplicationComponent, ApplicationComponentDict


class ListComponentsResponse(SdkBaseModel):
    application_component_list: Optional[list[ApplicationComponent]] = Field(
        default=UNSET, alias="ApplicationComponentList"
    )
    """The list of application components."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to request the next page of results."""


class ListComponentsResponseDict(TypedDict):
    application_component_list: NotRequired[list[ApplicationComponentDict]]
    next_token: NotRequired[str]
