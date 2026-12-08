from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IntegrationTypeListIntegrationsRequest(str, Enum):
    """To limit the results to integrations of a certain type, specify that type here."""

    OPENSEARCH = "OPENSEARCH"

    __str__ = str.__str__


IntegrationTypeListIntegrationsRequestOrStr: TypeAlias = Annotated[
    IntegrationTypeListIntegrationsRequest | str, open_enum_validator(IntegrationTypeListIntegrationsRequest)
]
