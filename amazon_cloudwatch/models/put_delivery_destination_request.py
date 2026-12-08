from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .delivery_destination_configuration import DeliveryDestinationConfiguration, DeliveryDestinationConfigurationDict
from .enums.delivery_destination_type_put_delivery_destination_request import (
    DeliveryDestinationTypePutDeliveryDestinationRequestOrStr,
)
from .enums.output_format_put_delivery_destination_request import OutputFormatPutDeliveryDestinationRequestOrStr


class PutDeliveryDestinationRequest(SdkBaseModel):
    name: str
    """A name for this delivery destination. This name must be unique for all delivery destinations in your account."""

    output_format: Optional[OutputFormatPutDeliveryDestinationRequestOrStr] = Field(default=UNSET, alias="outputFormat")
    """The format for the logs that this delivery destination will receive."""

    delivery_destination_configuration: Optional[DeliveryDestinationConfiguration] = Field(
        default=UNSET, alias="deliveryDestinationConfiguration"
    )
    delivery_destination_type: Optional[DeliveryDestinationTypePutDeliveryDestinationRequestOrStr] = Field(
        default=UNSET, alias="deliveryDestinationType"
    )
    """The type of delivery destination. This parameter specifies the target service where log data will be delivered.
    Valid values include: S3 - Amazon S3 for long-term storage and analytics CWL - CloudWatch Logs for centralized log
    management FH - Amazon Kinesis Data Firehose for real-time data streaming XRAY - Amazon Web Services X-Ray for
    distributed tracing and application monitoring The delivery destination type determines the format and configuration
    options available for log delivery."""

    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
    """The ARN of an IAM role in your account that CloudWatch Logs assumes to deliver to this delivery destination. The
    trust policy of the role must allow CloudWatch Logs to assume it. This parameter is supported only for X-Ray trace
    delivery destinations."""

    tags: Optional[dict[str, str]] = UNSET
    """An optional list of key-value pairs to associate with the resource. For more information about tagging, see
    Tagging Amazon Web Services resources"""


class PutDeliveryDestinationRequestDict(TypedDict):
    name: str
    output_format: NotRequired[OutputFormatPutDeliveryDestinationRequestOrStr]
    delivery_destination_configuration: NotRequired[DeliveryDestinationConfigurationDict]
    delivery_destination_type: NotRequired[DeliveryDestinationTypePutDeliveryDestinationRequestOrStr]
    role_arn: NotRequired[str]
    tags: NotRequired[dict[str, str]]
