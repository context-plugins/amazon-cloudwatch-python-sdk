from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .s3_delivery_configuration import S3DeliveryConfiguration, S3DeliveryConfigurationDict


class ConfigurationTemplateDeliveryConfigValues(SdkBaseModel):
    record_fields: Optional[list[str]] = Field(default=UNSET, alias="recordFields")
    """The default record fields that will be delivered when a list of record fields is not provided in a CreateDelivery
    operation."""

    field_delimiter: Optional[str] = Field(default=UNSET, alias="fieldDelimiter")
    """The default field delimiter that is used in a CreateDelivery operation when the field delimiter is not specified
    in that operation. The field delimiter is used only when the final output delivery is in Plain, W3C, or Raw
    format."""

    s3_delivery_configuration: Optional[S3DeliveryConfiguration] = Field(default=UNSET, alias="s3DeliveryConfiguration")


class ConfigurationTemplateDeliveryConfigValuesDict(TypedDict):
    record_fields: NotRequired[list[str]]
    field_delimiter: NotRequired[str]
    s3_delivery_configuration: NotRequired[S3DeliveryConfigurationDict]
