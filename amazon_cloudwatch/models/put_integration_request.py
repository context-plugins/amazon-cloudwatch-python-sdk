from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .resource_config import ResourceConfig, ResourceConfigDict


class PutIntegrationRequest(SdkBaseModel):
    integration_name: str = Field(alias="integrationName")
    """A name for the integration."""

    resource_config: ResourceConfig = Field(alias="resourceConfig")
    """Exactly one member is set."""

    integration_type: Literal["OPENSEARCH"] = Field(default="OPENSEARCH", alias="integrationType")
    """The type of integration. Currently, the only supported type is OPENSEARCH."""


class PutIntegrationRequestDict(TypedDict):
    integration_name: str
    resource_config: ResourceConfigDict
    integration_type: Literal["OPENSEARCH"]
