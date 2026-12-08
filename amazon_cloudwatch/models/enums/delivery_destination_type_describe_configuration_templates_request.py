from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DeliveryDestinationTypeDescribeConfigurationTemplatesRequest(str, Enum):
    S3 = "S3"
    CWL = "CWL"
    FH = "FH"
    XRAY = "XRAY"

    __str__ = str.__str__


DeliveryDestinationTypeDescribeConfigurationTemplatesRequestOrStr: TypeAlias = Annotated[
    DeliveryDestinationTypeDescribeConfigurationTemplatesRequest | str,
    open_enum_validator(DeliveryDestinationTypeDescribeConfigurationTemplatesRequest),
]
