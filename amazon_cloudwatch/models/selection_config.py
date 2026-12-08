from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_amazon_cloud_watch_operations_api import TypeAmazonCloudWatchOperationsApiOrStr


class SelectionConfig(SdkBaseModel):
    type_: TypeAmazonCloudWatchOperationsApiOrStr = Field(alias="Type")
    pattern: Optional[str] = Field(default=UNSET, alias="Pattern")
    """A prefix string or regular expression that specifies which operations to include in a service-level SLO. When
    SelectionType is PREFIX, this value is a prefix string that matches the beginning of operation names. When
    SelectionType is REGEX, this value is a regular expression that matches operation names."""


class SelectionConfigDict(TypedDict):
    type_: TypeAmazonCloudWatchOperationsApiOrStr
    pattern: NotRequired[str]
