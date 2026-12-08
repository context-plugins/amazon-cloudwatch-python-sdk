from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EventStatus(str, Enum):
    """The status of the configuration update event. Possible values include INFO, WARN, and ERROR."""

    INFO = "INFO"
    WARN = "WARN"
    ERROR = "ERROR"

    __str__ = str.__str__


EventStatusOrStr: TypeAlias = Annotated[EventStatus | str, open_enum_validator(EventStatus)]
