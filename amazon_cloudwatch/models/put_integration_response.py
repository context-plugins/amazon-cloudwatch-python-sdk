from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.integration_status_put_integration_response import IntegrationStatusPutIntegrationResponseOrStr


class PutIntegrationResponse(SdkBaseModel):
    integration_name: Optional[str] = Field(default=UNSET, alias="integrationName")
    """The name of the integration that you just created."""

    integration_status: Optional[IntegrationStatusPutIntegrationResponseOrStr] = Field(
        default=UNSET, alias="integrationStatus"
    )
    """The status of the integration that you just created. After you create an integration, it takes a few minutes to
    complete. During this time, you'll see the status as PROVISIONING."""


class PutIntegrationResponseDict(TypedDict):
    integration_name: NotRequired[str]
    integration_status: NotRequired[IntegrationStatusPutIntegrationResponseOrStr]
