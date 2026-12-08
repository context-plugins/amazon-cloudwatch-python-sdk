from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PolicyScope(str, Enum):
    """Specifies the scope of the resource policy. Valid values are ACCOUNT or RESOURCE. When not specified, defaults to
    ACCOUNT."""

    ACCOUNT = "ACCOUNT"
    RESOURCE = "RESOURCE"

    __str__ = str.__str__


PolicyScopeOrStr: TypeAlias = Annotated[PolicyScope | str, open_enum_validator(PolicyScope)]
