from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutManagedInsightRules(str, Enum):
    GRANITE_SERVICE_VERSION20100801_PUT_MANAGED_INSIGHT_RULES = "GraniteServiceVersion20100801.PutManagedInsightRules"

    __str__ = str.__str__


XAmzTargetPutManagedInsightRulesOrStr: TypeAlias = Annotated[
    XAmzTargetPutManagedInsightRules | str, open_enum_validator(XAmzTargetPutManagedInsightRules)
]
