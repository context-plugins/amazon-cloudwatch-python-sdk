from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListDashboardsInput(SdkBaseModel):
    dashboard_name_prefix: Optional[str] = Field(default=UNSET, alias="DashboardNamePrefix")
    """If you specify this parameter, only the dashboards with names starting with the specified string are listed. The
    maximum length is 255, and valid characters are A-Z, a-z, 0-9, ".", "-", and "_"."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token returned by a previous call to indicate that there is more data available."""


class ListDashboardsInputDict(TypedDict):
    dashboard_name_prefix: NotRequired[str]
    next_token: NotRequired[str]
