from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusGetInstrumentationConfigurationStatusRequest(str, Enum):
    """The single status to query for. If omitted, only ACTIVE status events are returned."""

    READY = "READY"
    ERROR = "ERROR"
    ACTIVE = "ACTIVE"
    DISABLED = "DISABLED"

    __str__ = str.__str__


StatusGetInstrumentationConfigurationStatusRequestOrStr: TypeAlias = Annotated[
    StatusGetInstrumentationConfigurationStatusRequest | str,
    open_enum_validator(StatusGetInstrumentationConfigurationStatusRequest),
]
