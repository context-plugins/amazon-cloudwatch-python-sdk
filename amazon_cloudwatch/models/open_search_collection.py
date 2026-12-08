from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .open_search_resource_status import OpenSearchResourceStatus, OpenSearchResourceStatusDict


class OpenSearchCollection(SdkBaseModel):
    collection_endpoint: Optional[str] = Field(default=UNSET, alias="collectionEndpoint")
    """The endpoint of the collection."""

    collection_arn: Optional[str] = Field(default=UNSET, alias="collectionArn")
    """The ARN of the collection."""

    status: Optional[OpenSearchResourceStatus] = UNSET


class OpenSearchCollectionDict(TypedDict):
    collection_endpoint: NotRequired[str]
    collection_arn: NotRequired[str]
    status: NotRequired[OpenSearchResourceStatusDict]
