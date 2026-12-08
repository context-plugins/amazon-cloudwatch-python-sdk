from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .application_info import ApplicationInfo, ApplicationInfoDict


class ListApplicationsResponse(SdkBaseModel):
    application_info_list: Optional[list[ApplicationInfo]] = Field(default=UNSET, alias="ApplicationInfoList")
    """The list of applications."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token used to retrieve the next page of results. This value is null when there are no more results to
    return."""


class ListApplicationsResponseDict(TypedDict):
    application_info_list: NotRequired[list[ApplicationInfoDict]]
    next_token: NotRequired[str]
