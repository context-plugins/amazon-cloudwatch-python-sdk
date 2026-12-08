from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeliveryDestinationConfiguration(SdkBaseModel):
    destination_resource_arn: str = Field(alias="destinationResourceArn")
    """The ARN of the Amazon Web Services destination that this delivery destination represents. That Amazon Web
    Services destination can be a log group in CloudWatch Logs, an Amazon S3 bucket, or a delivery stream in
    Firehose."""


class DeliveryDestinationConfigurationDict(TypedDict):
    destination_resource_arn: str
