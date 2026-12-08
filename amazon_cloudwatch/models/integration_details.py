from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .open_search_integration_details import OpenSearchIntegrationDetails, OpenSearchIntegrationDetailsDict


class IntegrationDetails(SdkBaseModel):
    """Exactly one member is set."""

    open_search_integration_details: Optional[OpenSearchIntegrationDetails] = Field(
        default=UNSET, alias="openSearchIntegrationDetails"
    )


class IntegrationDetailsDict(TypedDict):
    open_search_integration_details: NotRequired[OpenSearchIntegrationDetailsDict]
