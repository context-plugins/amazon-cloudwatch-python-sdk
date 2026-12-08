from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .s3_delivery_configuration import S3DeliveryConfiguration, S3DeliveryConfigurationDict


class CreateDeliveryRequest(SdkBaseModel):
    delivery_source_name: str = Field(alias="deliverySourceName")
    """The name of the delivery source to use for this delivery."""

    delivery_destination_arn: str = Field(alias="deliveryDestinationArn")
    """The ARN of the delivery destination to use for this delivery."""

    record_fields: Optional[list[str]] = Field(default=UNSET, alias="recordFields")
    """The list of record fields to be delivered to the destination, in order. If the delivery's log source has
    mandatory fields, they must be included in this list."""

    field_delimiter: Optional[str] = Field(default=UNSET, alias="fieldDelimiter")
    """The field delimiter to use between record fields when the final output format of a delivery is in Plain, W3C, or
    Raw format."""

    s3_delivery_configuration: Optional[S3DeliveryConfiguration] = Field(default=UNSET, alias="s3DeliveryConfiguration")
    tags: Optional[dict[str, str]] = UNSET
    """An optional list of key-value pairs to associate with the resource. For more information about tagging, see
    Tagging Amazon Web Services resources"""


class CreateDeliveryRequestDict(TypedDict):
    delivery_source_name: str
    delivery_destination_arn: str
    record_fields: NotRequired[list[str]]
    field_delimiter: NotRequired[str]
    s3_delivery_configuration: NotRequired[S3DeliveryConfigurationDict]
    tags: NotRequired[dict[str, str]]
