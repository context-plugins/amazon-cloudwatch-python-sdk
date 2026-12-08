from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .open_search_resource_status import OpenSearchResourceStatus, OpenSearchResourceStatusDict


class OpenSearchWorkspace(SdkBaseModel):
    workspace_id: Optional[str] = Field(default=UNSET, alias="workspaceId")
    """The ID of this workspace."""

    status: Optional[OpenSearchResourceStatus] = UNSET


class OpenSearchWorkspaceDict(TypedDict):
    workspace_id: NotRequired[str]
    status: NotRequired[OpenSearchResourceStatusDict]
