from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProvisionedResourceCleanupCanaryDryRunStartRequest(str, Enum):
    """Specifies whether to also delete the Lambda functions and layers used by this canary when the canary is deleted.
    If you omit this parameter, the default of AUTOMATIC is used, which means that the Lambda functions and layers will
    be deleted when the canary is deleted. If the value of this parameter is OFF, then the value of the DeleteLambda
    parameter of the DeleteCanary operation determines whether the Lambda functions and layers will be deleted."""

    AUTOMATIC = "AUTOMATIC"
    OFF = "OFF"

    __str__ = str.__str__


ProvisionedResourceCleanupCanaryDryRunStartRequestOrStr: TypeAlias = Annotated[
    ProvisionedResourceCleanupCanaryDryRunStartRequest | str,
    open_enum_validator(ProvisionedResourceCleanupCanaryDryRunStartRequest),
]
