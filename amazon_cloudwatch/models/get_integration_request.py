from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetIntegrationRequest(SdkBaseModel):
    integration_name: str = Field(alias="integrationName")
    """The name of the integration that you want to find information about. To find the name of your integration, use
    ListIntegrations"""


class GetIntegrationRequestDict(TypedDict):
    integration_name: str
