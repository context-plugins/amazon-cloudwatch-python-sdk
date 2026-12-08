from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .s3_delivery_configuration import S3DeliveryConfiguration, S3DeliveryConfigurationDict


class UpdateDeliveryConfigurationRequest(SdkBaseModel):
    id: str
    """The ID of the delivery to be updated by this request."""

    record_fields: Optional[list[str]] = Field(default=UNSET, alias="recordFields")
    """The list of record fields to be delivered to the destination, in order. If the delivery's log source has
    mandatory fields, they must be included in this list."""

    field_delimiter: Optional[str] = Field(default=UNSET, alias="fieldDelimiter")
    """The field delimiter to use between record fields when the final output format of a delivery is in Plain, W3C, or
    Raw format."""

    s3_delivery_configuration: Optional[S3DeliveryConfiguration] = Field(default=UNSET, alias="s3DeliveryConfiguration")


class UpdateDeliveryConfigurationRequestDict(TypedDict):
    id: str
    record_fields: NotRequired[list[str]]
    field_delimiter: NotRequired[str]
    s3_delivery_configuration: NotRequired[S3DeliveryConfigurationDict]
