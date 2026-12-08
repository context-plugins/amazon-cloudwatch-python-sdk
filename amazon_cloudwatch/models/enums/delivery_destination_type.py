from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DeliveryDestinationType(str, Enum):
    """Displays whether the delivery destination associated with this delivery is CloudWatch Logs, Amazon S3, Firehose,
    or X-Ray."""

    S3 = "S3"
    CWL = "CWL"
    FH = "FH"
    XRAY = "XRAY"

    __str__ = str.__str__


DeliveryDestinationTypeOrStr: TypeAlias = Annotated[
    DeliveryDestinationType | str, open_enum_validator(DeliveryDestinationType)
]
