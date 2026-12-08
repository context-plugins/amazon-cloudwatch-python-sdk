from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IntegrationStatusListIntegrationsRequest(str, Enum):
    """To limit the results to integrations with a certain status, specify that status here."""

    PROVISIONING = "PROVISIONING"
    ACTIVE = "ACTIVE"
    FAILED = "FAILED"

    __str__ = str.__str__


IntegrationStatusListIntegrationsRequestOrStr: TypeAlias = Annotated[
    IntegrationStatusListIntegrationsRequest | str, open_enum_validator(IntegrationStatusListIntegrationsRequest)
]
