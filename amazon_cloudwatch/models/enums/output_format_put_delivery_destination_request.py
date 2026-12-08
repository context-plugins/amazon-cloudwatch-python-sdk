from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OutputFormatPutDeliveryDestinationRequest(str, Enum):
    """The format for the logs that this delivery destination will receive."""

    JSON = "json"
    PLAIN = "plain"
    W3C = "w3c"
    RAW = "raw"
    PARQUET = "parquet"

    __str__ = str.__str__


OutputFormatPutDeliveryDestinationRequestOrStr: TypeAlias = Annotated[
    OutputFormatPutDeliveryDestinationRequest | str, open_enum_validator(OutputFormatPutDeliveryDestinationRequest)
]
