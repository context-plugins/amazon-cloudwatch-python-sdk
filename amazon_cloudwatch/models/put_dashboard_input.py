from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class PutDashboardInput(SdkBaseModel):
    dashboard_name: str = Field(alias="DashboardName")
    """The name of the dashboard. If a dashboard with this name already exists, this call modifies that dashboard,
    replacing its current contents. Otherwise, a new dashboard is created. The maximum length is 255, and valid
    characters are A-Z, a-z, 0-9, "-", and "_". This parameter is required."""

    dashboard_body: str = Field(alias="DashboardBody")
    """The detailed information about the dashboard in JSON format, including the widgets to include and their location
    on the dashboard. This parameter is required. For more information about the syntax, see Dashboard Body Structure
    and Syntax."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A list of key-value pairs to associate with the dashboard. You can associate as many as 50 tags with a dashboard.
    Tags can help you organize and categorize your dashboards. You can also use them to scope user permissions by
    granting a user permission to access or change only dashboards with certain tag values. You can use this parameter
    only when creating a new dashboard. If you specify Tags when updating an existing dashboard, the tag updates are
    ignored. To add or update tags on an existing dashboard, use TagResource. To remove tags, use UntagResource."""


class PutDashboardInputDict(TypedDict):
    dashboard_name: str
    dashboard_body: str
    tags: NotRequired[list[TagModelDict]]
