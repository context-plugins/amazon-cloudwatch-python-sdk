from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DiscoveryType(str, Enum):
    """The method used by Application Insights to onboard your resources."""

    RESOURCE_GROUP_BASED = "RESOURCE_GROUP_BASED"
    ACCOUNT_BASED = "ACCOUNT_BASED"

    __str__ = str.__str__


DiscoveryTypeOrStr: TypeAlias = Annotated[DiscoveryType | str, open_enum_validator(DiscoveryType)]
