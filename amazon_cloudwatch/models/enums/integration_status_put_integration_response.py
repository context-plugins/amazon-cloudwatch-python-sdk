from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IntegrationStatusPutIntegrationResponse(str, Enum):
    """The status of the integration that you just created. After you create an integration, it takes a few minutes to
    complete. During this time, you'll see the status as PROVISIONING."""

    PROVISIONING = "PROVISIONING"
    ACTIVE = "ACTIVE"
    FAILED = "FAILED"

    __str__ = str.__str__


IntegrationStatusPutIntegrationResponseOrStr: TypeAlias = Annotated[
    IntegrationStatusPutIntegrationResponse | str, open_enum_validator(IntegrationStatusPutIntegrationResponse)
]
