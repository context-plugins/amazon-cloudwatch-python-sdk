from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_amazon_cloud_watch_integration_api import StatusAmazonCloudWatchIntegrationApiOrStr


class OpenSearchResourceStatus(SdkBaseModel):
    status: Optional[StatusAmazonCloudWatchIntegrationApiOrStr] = UNSET
    """The current status of this resource."""

    status_message: Optional[str] = Field(default=UNSET, alias="statusMessage")
    """A message with additional information about the status of this resource."""


class OpenSearchResourceStatusDict(TypedDict):
    status: NotRequired[StatusAmazonCloudWatchIntegrationApiOrStr]
    status_message: NotRequired[str]
