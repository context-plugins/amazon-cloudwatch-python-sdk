from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IntegrationType(str, Enum):
    """The type of integration. Integrations with OpenSearch Service have the type OPENSEARCH."""

    OPENSEARCH = "OPENSEARCH"

    __str__ = str.__str__


IntegrationTypeOrStr: TypeAlias = Annotated[IntegrationType | str, open_enum_validator(IntegrationType)]
