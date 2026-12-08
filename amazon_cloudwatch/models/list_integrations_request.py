from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.integration_status_list_integrations_request import IntegrationStatusListIntegrationsRequestOrStr
from .enums.integration_type_list_integrations_request import IntegrationTypeListIntegrationsRequestOrStr


class ListIntegrationsRequest(SdkBaseModel):
    integration_name_prefix: Optional[str] = Field(default=UNSET, alias="integrationNamePrefix")
    """To limit the results to integrations that start with a certain name prefix, specify that name prefix here."""

    integration_type: Optional[IntegrationTypeListIntegrationsRequestOrStr] = Field(
        default=UNSET, alias="integrationType"
    )
    """To limit the results to integrations of a certain type, specify that type here."""

    integration_status: Optional[IntegrationStatusListIntegrationsRequestOrStr] = Field(
        default=UNSET, alias="integrationStatus"
    )
    """To limit the results to integrations with a certain status, specify that status here."""


class ListIntegrationsRequestDict(TypedDict):
    integration_name_prefix: NotRequired[str]
    integration_type: NotRequired[IntegrationTypeListIntegrationsRequestOrStr]
    integration_status: NotRequired[IntegrationStatusListIntegrationsRequestOrStr]
