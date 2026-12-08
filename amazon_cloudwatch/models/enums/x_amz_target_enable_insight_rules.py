from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetEnableInsightRules(str, Enum):
    GRANITE_SERVICE_VERSION20100801_ENABLE_INSIGHT_RULES = "GraniteServiceVersion20100801.EnableInsightRules"

    __str__ = str.__str__


XAmzTargetEnableInsightRulesOrStr: TypeAlias = Annotated[
    XAmzTargetEnableInsightRules | str, open_enum_validator(XAmzTargetEnableInsightRules)
]
