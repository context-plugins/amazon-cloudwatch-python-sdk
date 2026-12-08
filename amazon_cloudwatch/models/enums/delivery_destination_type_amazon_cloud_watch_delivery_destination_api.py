from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DeliveryDestinationTypeAmazonCloudWatchDeliveryDestinationApi(str, Enum):
    """Displays whether this delivery destination is CloudWatch Logs, Amazon S3, Firehose, or X-Ray."""

    S3 = "S3"
    CWL = "CWL"
    FH = "FH"
    XRAY = "XRAY"

    __str__ = str.__str__


DeliveryDestinationTypeAmazonCloudWatchDeliveryDestinationApiOrStr: TypeAlias = Annotated[
    DeliveryDestinationTypeAmazonCloudWatchDeliveryDestinationApi | str,
    open_enum_validator(DeliveryDestinationTypeAmazonCloudWatchDeliveryDestinationApi),
]
