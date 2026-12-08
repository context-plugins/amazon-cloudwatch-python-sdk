from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.delivery_destination_type import DeliveryDestinationTypeOrStr
from .s3_delivery_configuration import S3DeliveryConfiguration, S3DeliveryConfigurationDict


class Delivery(SdkBaseModel):
    id: Optional[str] = UNSET
    """The unique ID that identifies this delivery in your account."""

    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) that uniquely identifies this delivery."""

    delivery_source_name: Optional[str] = Field(default=UNSET, alias="deliverySourceName")
    """The name of the delivery source that is associated with this delivery."""

    delivery_destination_arn: Optional[str] = Field(default=UNSET, alias="deliveryDestinationArn")
    """The ARN of the delivery destination that is associated with this delivery."""

    delivery_destination_type: Optional[DeliveryDestinationTypeOrStr] = Field(
        default=UNSET, alias="deliveryDestinationType"
    )
    """Displays whether the delivery destination associated with this delivery is CloudWatch Logs, Amazon S3, Firehose,
    or X-Ray."""

    record_fields: Optional[list[str]] = Field(default=UNSET, alias="recordFields")
    """The record fields used in this delivery."""

    field_delimiter: Optional[str] = Field(default=UNSET, alias="fieldDelimiter")
    """The field delimiter that is used between record fields when the final output format of a delivery is in Plain,
    W3C, or Raw format."""

    s3_delivery_configuration: Optional[S3DeliveryConfiguration] = Field(default=UNSET, alias="s3DeliveryConfiguration")
    tags: Optional[dict[str, str]] = UNSET
    """The tags that have been assigned to this delivery."""


class DeliveryDict(TypedDict):
    id: NotRequired[str]
    arn: NotRequired[str]
    delivery_source_name: NotRequired[str]
    delivery_destination_arn: NotRequired[str]
    delivery_destination_type: NotRequired[DeliveryDestinationTypeOrStr]
    record_fields: NotRequired[list[str]]
    field_delimiter: NotRequired[str]
    s3_delivery_configuration: NotRequired[S3DeliveryConfigurationDict]
    tags: NotRequired[dict[str, str]]
