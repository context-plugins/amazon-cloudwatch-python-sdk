from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IntegrationStatus(str, Enum):
    """The current status of this integration."""

    PROVISIONING = "PROVISIONING"
    ACTIVE = "ACTIVE"
    FAILED = "FAILED"

    __str__ = str.__str__


IntegrationStatusOrStr: TypeAlias = Annotated[IntegrationStatus | str, open_enum_validator(IntegrationStatus)]
