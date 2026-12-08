from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.type_amazon_cloud_watch_transformer_api import TypeAmazonCloudWatchTransformerApiOrStr


class TypeConverterEntry(SdkBaseModel):
    key: str
    """The key with the value that is to be converted to a different type."""

    type_: TypeAmazonCloudWatchTransformerApiOrStr = Field(alias="type")
    """The type to convert the field value to. Valid values are integer, double, string and boolean."""


class TypeConverterEntryDict(TypedDict):
    key: str
    type_: TypeAmazonCloudWatchTransformerApiOrStr
