from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .delivery_destination_configuration import DeliveryDestinationConfiguration, DeliveryDestinationConfigurationDict
from .enums.delivery_destination_type_amazon_cloud_watch_delivery_destination_api import (
    DeliveryDestinationTypeAmazonCloudWatchDeliveryDestinationApiOrStr,
)
from .enums.output_format import OutputFormatOrStr


class DeliveryDestination(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of this delivery destination."""

    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) that uniquely identifies this delivery destination."""

    delivery_destination_type: Optional[DeliveryDestinationTypeAmazonCloudWatchDeliveryDestinationApiOrStr] = Field(
        default=UNSET, alias="deliveryDestinationType"
    )
    """Displays whether this delivery destination is CloudWatch Logs, Amazon S3, Firehose, or X-Ray."""

    output_format: Optional[OutputFormatOrStr] = Field(default=UNSET, alias="outputFormat")
    """The format of the logs that are sent to this delivery destination."""

    delivery_destination_configuration: Optional[DeliveryDestinationConfiguration] = Field(
        default=UNSET, alias="deliveryDestinationConfiguration"
    )
    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
    """The ARN of the IAM role that CloudWatch Logs assumes to deliver to this delivery destination. This field is
    present only for X-Ray trace delivery destinations that were created with a role."""

    tags: Optional[dict[str, str]] = UNSET
    """The tags that have been assigned to this delivery destination."""


class DeliveryDestinationDict(TypedDict):
    name: NotRequired[str]
    arn: NotRequired[str]
    delivery_destination_type: NotRequired[DeliveryDestinationTypeAmazonCloudWatchDeliveryDestinationApiOrStr]
    output_format: NotRequired[OutputFormatOrStr]
    delivery_destination_configuration: NotRequired[DeliveryDestinationConfigurationDict]
    role_arn: NotRequired[str]
    tags: NotRequired[dict[str, str]]
