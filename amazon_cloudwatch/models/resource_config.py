from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .open_search_resource_config import OpenSearchResourceConfig, OpenSearchResourceConfigDict


class ResourceConfig(SdkBaseModel):
    """Exactly one member is set."""

    open_search_resource_config: Optional[OpenSearchResourceConfig] = Field(
        default=UNSET, alias="openSearchResourceConfig"
    )


class ResourceConfigDict(TypedDict):
    open_search_resource_config: NotRequired[OpenSearchResourceConfigDict]
