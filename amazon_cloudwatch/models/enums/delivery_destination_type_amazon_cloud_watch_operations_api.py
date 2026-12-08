from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DeliveryDestinationTypeAmazonCloudWatchOperationsApi(str, Enum):
    """A string specifying which destination type this configuration template applies to."""

    S3 = "S3"
    CWL = "CWL"
    FH = "FH"
    XRAY = "XRAY"

    __str__ = str.__str__


DeliveryDestinationTypeAmazonCloudWatchOperationsApiOrStr: TypeAlias = Annotated[
    DeliveryDestinationTypeAmazonCloudWatchOperationsApi | str,
    open_enum_validator(DeliveryDestinationTypeAmazonCloudWatchOperationsApi),
]
