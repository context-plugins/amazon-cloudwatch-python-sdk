from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PolicyScopeResourcePolicy(str, Enum):
    """Specifies scope of the resource policy. Valid values are ACCOUNT or RESOURCE."""

    ACCOUNT = "ACCOUNT"
    RESOURCE = "RESOURCE"

    __str__ = str.__str__


PolicyScopeResourcePolicyOrStr: TypeAlias = Annotated[
    PolicyScopeResourcePolicy | str, open_enum_validator(PolicyScopeResourcePolicy)
]
