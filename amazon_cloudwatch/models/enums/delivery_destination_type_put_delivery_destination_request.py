from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DeliveryDestinationTypePutDeliveryDestinationRequest(str, Enum):
    """The type of delivery destination. This parameter specifies the target service where log data will be delivered.
    Valid values include: S3 - Amazon S3 for long-term storage and analytics CWL - CloudWatch Logs for centralized log
    management FH - Amazon Kinesis Data Firehose for real-time data streaming XRAY - Amazon Web Services X-Ray for
    distributed tracing and application monitoring The delivery destination type determines the format and configuration
    options available for log delivery."""

    S3 = "S3"
    CWL = "CWL"
    FH = "FH"
    XRAY = "XRAY"

    __str__ = str.__str__


DeliveryDestinationTypePutDeliveryDestinationRequestOrStr: TypeAlias = Annotated[
    DeliveryDestinationTypePutDeliveryDestinationRequest | str,
    open_enum_validator(DeliveryDestinationTypePutDeliveryDestinationRequest),
]
