from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListManagedInsightRules(str, Enum):
    GRANITE_SERVICE_VERSION20100801_LIST_MANAGED_INSIGHT_RULES = "GraniteServiceVersion20100801.ListManagedInsightRules"

    __str__ = str.__str__


XAmzTargetListManagedInsightRulesOrStr: TypeAlias = Annotated[
    XAmzTargetListManagedInsightRules | str, open_enum_validator(XAmzTargetListManagedInsightRules)
]
