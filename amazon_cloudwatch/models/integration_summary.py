from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.integration_status import IntegrationStatusOrStr
from .enums.integration_type import IntegrationTypeOrStr


class IntegrationSummary(SdkBaseModel):
    integration_name: Optional[str] = Field(default=UNSET, alias="integrationName")
    """The name of this integration."""

    integration_type: Optional[IntegrationTypeOrStr] = Field(default=UNSET, alias="integrationType")
    """The type of integration. Integrations with OpenSearch Service have the type OPENSEARCH."""

    integration_status: Optional[IntegrationStatusOrStr] = Field(default=UNSET, alias="integrationStatus")
    """The current status of this integration."""


class IntegrationSummaryDict(TypedDict):
    integration_name: NotRequired[str]
    integration_type: NotRequired[IntegrationTypeOrStr]
    integration_status: NotRequired[IntegrationStatusOrStr]
