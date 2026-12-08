from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .open_search_resource_status import OpenSearchResourceStatus, OpenSearchResourceStatusDict


class OpenSearchApplication(SdkBaseModel):
    application_endpoint: Optional[str] = Field(default=UNSET, alias="applicationEndpoint")
    """The endpoint of the application."""

    application_arn: Optional[str] = Field(default=UNSET, alias="applicationArn")
    """The Amazon Resource Name (ARN) of the application."""

    application_id: Optional[str] = Field(default=UNSET, alias="applicationId")
    """The ID of the application."""

    status: Optional[OpenSearchResourceStatus] = UNSET


class OpenSearchApplicationDict(TypedDict):
    application_endpoint: NotRequired[str]
    application_arn: NotRequired[str]
    application_id: NotRequired[str]
    status: NotRequired[OpenSearchResourceStatusDict]
