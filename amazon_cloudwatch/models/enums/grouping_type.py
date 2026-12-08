from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class GroupingType(str, Enum):
    """Application Insights can create applications based on a resource group or on an account. To create an
    account-based application using all of the resources in the account, set this parameter to ACCOUNT_BASED."""

    ACCOUNT_BASED = "ACCOUNT_BASED"

    __str__ = str.__str__


GroupingTypeOrStr: TypeAlias = Annotated[GroupingType | str, open_enum_validator(GroupingType)]
