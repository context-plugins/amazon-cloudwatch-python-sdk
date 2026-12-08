from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteIntegrationRequest(SdkBaseModel):
    integration_name: str = Field(alias="integrationName")
    """The name of the integration to delete. To find the name of your integration, use ListIntegrations."""

    force: Optional[bool] = UNSET
    """Specify true to force the deletion of the integration even if vended logs dashboards currently exist. The default
    is false."""


class DeleteIntegrationRequestDict(TypedDict):
    integration_name: str
    force: NotRequired[bool]
