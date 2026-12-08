from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.integration_status import IntegrationStatusOrStr
from .enums.integration_type import IntegrationTypeOrStr
from .integration_details import IntegrationDetails, IntegrationDetailsDict


class GetIntegrationResponse(SdkBaseModel):
    integration_name: Optional[str] = Field(default=UNSET, alias="integrationName")
    """The name of the integration."""

    integration_type: Optional[IntegrationTypeOrStr] = Field(default=UNSET, alias="integrationType")
    """The type of integration. Integrations with OpenSearch Service have the type OPENSEARCH."""

    integration_status: Optional[IntegrationStatusOrStr] = Field(default=UNSET, alias="integrationStatus")
    """The current status of this integration."""

    integration_details: Optional[IntegrationDetails] = Field(default=UNSET, alias="integrationDetails")
    """Exactly one member is set."""


class GetIntegrationResponseDict(TypedDict):
    integration_name: NotRequired[str]
    integration_type: NotRequired[IntegrationTypeOrStr]
    integration_status: NotRequired[IntegrationStatusOrStr]
    integration_details: NotRequired[IntegrationDetailsDict]
