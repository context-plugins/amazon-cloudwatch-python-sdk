from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusGetInstrumentationConfigurationStatusResponse(str, Enum):
    """The status that was queried. If not specified in the request, this is ACTIVE."""

    READY = "READY"
    ERROR = "ERROR"
    ACTIVE = "ACTIVE"
    DISABLED = "DISABLED"

    __str__ = str.__str__


StatusGetInstrumentationConfigurationStatusResponseOrStr: TypeAlias = Annotated[
    StatusGetInstrumentationConfigurationStatusResponse | str,
    open_enum_validator(StatusGetInstrumentationConfigurationStatusResponse),
]
